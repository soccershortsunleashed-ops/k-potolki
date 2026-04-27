#!/usr/bin/env python3
"""Full donor crawl for k-potolki.ru with HTML + image/video asset download."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import mimetypes
import re
import time
from collections import defaultdict, deque
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple
from urllib.parse import ParseResult, urljoin, urlparse, urlunparse, urldefrag
from xml.etree import ElementTree as ET

import requests
from bs4 import BeautifulSoup

IMAGE_EXTS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".webp",
    ".svg",
    ".bmp",
    ".ico",
    ".avif",
}
VIDEO_EXTS = {".mp4", ".webm", ".mov", ".m4v", ".avi", ".mkv"}
MEDIA_EXTS = IMAGE_EXTS | VIDEO_EXTS
TEXT_CONTENT_MARKERS = ("text/html", "application/xhtml+xml")


@dataclass
class PageRecord:
    url: str
    status_code: int
    content_type: str
    title: str
    html_file: str
    error: str
    discovered_from: str


@dataclass
class AssetRecord:
    url: str
    local_path: str
    status_code: int
    content_type: str
    size_bytes: int
    pages_count: int
    pages: str
    error: str


def canonicalize_base_url(base_url: str) -> str:
    parsed = urlparse(base_url)
    if not parsed.scheme:
        parsed = urlparse("https://" + base_url)
    parsed = parsed._replace(scheme="https", fragment="")
    if not parsed.path:
        parsed = parsed._replace(path="/")
    return parsed.geturl().rstrip("/")


def is_internal_host(host: str, root_host: str) -> bool:
    return host == root_host or host.endswith("." + root_host)


def _norm_parsed(parsed: ParseResult, drop_query: bool) -> str:
    scheme = "https"
    netloc = parsed.netloc.lower()
    path = parsed.path or "/"
    path = re.sub(r"/{2,}", "/", path)
    if drop_query:
        query = ""
    else:
        query = parsed.query
    norm = parsed._replace(scheme=scheme, netloc=netloc, path=path, query=query, fragment="")
    return urlunparse(norm)


def normalize_page_url(raw_url: str, base_url: str, root_host: str) -> Optional[str]:
    if not raw_url:
        return None
    joined = urljoin(base_url + "/", raw_url.strip())
    clean, _ = urldefrag(joined)
    parsed = urlparse(clean)
    if parsed.scheme not in {"http", "https"}:
        return None
    if not is_internal_host(parsed.netloc.lower(), root_host):
        return None
    norm = _norm_parsed(parsed, drop_query=True)
    if norm.endswith("/") and norm != f"https://{root_host}/":
        norm = norm[:-1]
    return norm


def normalize_asset_url(raw_url: str, base_url: str, root_host: str) -> Optional[str]:
    if not raw_url:
        return None
    joined = urljoin(base_url + "/", raw_url.strip())
    clean, _ = urldefrag(joined)
    parsed = urlparse(clean)
    if parsed.scheme not in {"http", "https"}:
        return None
    if not is_internal_host(parsed.netloc.lower(), root_host):
        return None
    return _norm_parsed(parsed, drop_query=False)


def url_is_media(url: str) -> bool:
    ext = Path(urlparse(url).path).suffix.lower()
    return ext in MEDIA_EXTS


def page_output_path(out_root: Path, page_url: str) -> Path:
    parsed = urlparse(page_url)
    path = parsed.path.lstrip("/")
    if not path:
        return out_root / "html" / "index.html"
    p = Path(path)
    if parsed.path.endswith("/"):
        return out_root / "html" / p / "index.html"
    if p.suffix.lower() in {".html", ".htm", ".php"}:
        return out_root / "html" / p
    return out_root / "html" / p / "index.html"


def asset_output_path(out_root: Path, asset_url: str, content_type: str = "") -> Path:
    parsed = urlparse(asset_url)
    safe_host = parsed.netloc.replace(":", "_")
    raw_path = parsed.path.lstrip("/")
    if not raw_path:
        raw_path = "root_asset"
    p = Path(raw_path)
    suffix = p.suffix.lower()
    if not suffix and content_type:
        guessed = mimetypes.guess_extension(content_type.split(";")[0].strip()) or ""
        if guessed:
            p = p.with_suffix(guessed)
    if not p.suffix:
        p = p.with_suffix(".bin")

    if parsed.query:
        qh = hashlib.md5(parsed.query.encode("utf-8")).hexdigest()[:10]
        p = p.with_name(f"{p.stem}__q{qh}{p.suffix}")

    out_file = out_root / "assets" / safe_host / p
    # Windows path safety for very long decoded file names.
    if len(str(out_file)) > 240:
        digest = hashlib.sha1(asset_url.encode("utf-8")).hexdigest()
        out_file = out_root / "assets" / safe_host / "_long" / f"{digest}{p.suffix}"
    return out_file


def extract_style_urls(style_value: str) -> List[str]:
    urls: List[str] = []
    for m in re.finditer(r"url\((.*?)\)", style_value or "", flags=re.IGNORECASE):
        val = m.group(1).strip().strip('"').strip("'")
        if val and not val.startswith("data:"):
            urls.append(val)
    return urls


def parse_srcset(srcset: str) -> Iterable[str]:
    for chunk in (srcset or "").split(","):
        token = chunk.strip()
        if not token:
            continue
        yield token.split(" ", 1)[0].strip()


def extract_page_links_and_assets(
    html: str, page_url: str, base_url: str, root_host: str
) -> Tuple[Set[str], Set[str], str]:
    soup = BeautifulSoup(html, "html.parser")
    title = (soup.title.get_text(strip=True) if soup.title else "")

    links: Set[str] = set()
    assets: Set[str] = set()

    for a in soup.select("a[href]"):
        href = a.get("href", "").strip()
        if not href:
            continue
        candidate = normalize_page_url(href, base_url, root_host)
        if candidate:
            if url_is_media(candidate):
                assets.add(candidate)
            else:
                links.add(candidate)

    media_attr_selectors = [
        ("img[src]", "src"),
        ("img[data-src]", "data-src"),
        ("img[data-lazy-src]", "data-lazy-src"),
        ("img[data-original]", "data-original"),
        ("source[src]", "src"),
        ("video[src]", "src"),
        ("video[poster]", "poster"),
    ]

    for selector, attr in media_attr_selectors:
        for node in soup.select(selector):
            raw = node.get(attr, "").strip()
            candidate = normalize_asset_url(raw, base_url, root_host)
            if candidate and url_is_media(candidate):
                assets.add(candidate)

    for node in soup.select("[srcset]"):
        for raw in parse_srcset(node.get("srcset", "")):
            candidate = normalize_asset_url(raw, base_url, root_host)
            if candidate and url_is_media(candidate):
                assets.add(candidate)

    for node in soup.select("[data-srcset]"):
        for raw in parse_srcset(node.get("data-srcset", "")):
            candidate = normalize_asset_url(raw, base_url, root_host)
            if candidate and url_is_media(candidate):
                assets.add(candidate)

    for node in soup.select("[style]"):
        for raw in extract_style_urls(node.get("style", "")):
            candidate = normalize_asset_url(raw, base_url, root_host)
            if candidate and url_is_media(candidate):
                assets.add(candidate)

    return links, assets, title


def fetch_text(session: requests.Session, url: str, timeout: int) -> Tuple[int, str, str]:
    r = session.get(url, timeout=timeout, allow_redirects=True)
    content_type = r.headers.get("Content-Type", "")
    text = r.text if any(marker in content_type.lower() for marker in TEXT_CONTENT_MARKERS) else ""
    return r.status_code, content_type, text


def fetch_sitemap_urls(session: requests.Session, base_url: str, root_host: str, timeout: int) -> Set[str]:
    seeds: Set[str] = set()
    sitemap_queue: deque[str] = deque(
        [
            f"{base_url}/sitemap.xml",
            f"{base_url}/sitemap_index.xml",
            f"{base_url}/sitemap-index.xml",
        ]
    )
    visited_sitemaps: Set[str] = set()

    while sitemap_queue:
        sitemap_url = sitemap_queue.popleft()
        if sitemap_url in visited_sitemaps:
            continue
        visited_sitemaps.add(sitemap_url)

        try:
            r = session.get(sitemap_url, timeout=timeout, allow_redirects=True)
            if r.status_code != 200 or "xml" not in r.headers.get("Content-Type", "").lower():
                continue
            root = ET.fromstring(r.content)
        except Exception:
            continue

        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [n.text.strip() for n in root.findall(".//sm:loc", ns) if n.text and n.text.strip()]
        for loc in locs:
            norm_page = normalize_page_url(loc, base_url, root_host)
            if norm_page:
                if loc.lower().endswith(".xml"):
                    sitemap_queue.append(loc)
                else:
                    seeds.add(norm_page)

    return seeds


def fetch_karta_sajta_urls(session: requests.Session, base_url: str, root_host: str, timeout: int) -> Set[str]:
    links: Set[str] = set()
    karta_url = f"{base_url}/karta-sajta"
    try:
        status, content_type, html = fetch_text(session, karta_url, timeout)
        if status != 200 or not html:
            return links
    except Exception:
        return links

    soup = BeautifulSoup(html, "html.parser")
    for a in soup.select("a[href]"):
        u = normalize_page_url(a.get("href", ""), base_url, root_host)
        if u:
            links.add(u)
    links.add(normalize_page_url(karta_url, base_url, root_host) or karta_url)
    return links


def crawl_pages(
    session: requests.Session,
    base_url: str,
    root_host: str,
    out_root: Path,
    seed_urls: Set[str],
    timeout: int,
    delay_sec: float,
    max_pages: int,
    follow_links: bool,
) -> Tuple[List[PageRecord], List[Tuple[str, str]], Dict[str, Set[str]]]:
    pages: List[PageRecord] = []
    links_graph: List[Tuple[str, str]] = []
    page_assets: Dict[str, Set[str]] = defaultdict(set)

    queue: deque[Tuple[str, str]] = deque((u, "seed") for u in sorted(seed_urls))
    visited: Set[str] = set()

    while queue and len(visited) < max_pages:
        current, discovered_from = queue.popleft()
        if current in visited:
            continue
        visited.add(current)

        status_code = 0
        content_type = ""
        title = ""
        html_file = ""
        err = ""

        try:
            status_code, content_type, html = fetch_text(session, current, timeout)
            if status_code == 200 and html:
                out_file = page_output_path(out_root, current)
                out_file.parent.mkdir(parents=True, exist_ok=True)
                out_file.write_text(html, encoding="utf-8")
                html_file = str(out_file.relative_to(out_root)).replace("\\", "/")

                found_links, found_assets, title = extract_page_links_and_assets(
                    html=html, page_url=current, base_url=base_url, root_host=root_host
                )
                page_assets[current].update(found_assets)
                for dst in sorted(found_links):
                    links_graph.append((current, dst))
                    if follow_links and dst not in visited:
                        queue.append((dst, current))
        except Exception as e:
            err = str(e)

        pages.append(
            PageRecord(
                url=current,
                status_code=status_code,
                content_type=content_type,
                title=title,
                html_file=html_file,
                error=err,
                discovered_from=discovered_from,
            )
        )
        if delay_sec > 0:
            time.sleep(delay_sec)

    return pages, links_graph, page_assets


def download_assets(
    session: requests.Session,
    out_root: Path,
    asset_to_pages: Dict[str, Set[str]],
    timeout: int,
    delay_sec: float,
) -> List[AssetRecord]:
    result: List[AssetRecord] = []
    for idx, asset_url in enumerate(sorted(asset_to_pages.keys()), start=1):
        status_code = 0
        content_type = ""
        size_bytes = 0
        local_path = ""
        err = ""

        try:
            pre_path = asset_output_path(out_root, asset_url, content_type="")
            if pre_path.exists():
                size_bytes = pre_path.stat().st_size
                local_path = str(pre_path.relative_to(out_root)).replace("\\", "/")
                status_code = 200
                content_type = "cached"
            else:
                r = session.get(asset_url, timeout=timeout, stream=True, allow_redirects=True)
                status_code = r.status_code
                content_type = r.headers.get("Content-Type", "")
                if r.status_code == 200:
                    out_file = asset_output_path(out_root, asset_url, content_type=content_type)
                    out_file.parent.mkdir(parents=True, exist_ok=True)
                    with out_file.open("wb") as f:
                        for chunk in r.iter_content(chunk_size=1024 * 64):
                            if chunk:
                                f.write(chunk)
                    size_bytes = out_file.stat().st_size
                    local_path = str(out_file.relative_to(out_root)).replace("\\", "/")
                else:
                    err = f"http_{r.status_code}"
        except Exception as e:
            err = str(e)

        pages = sorted(asset_to_pages[asset_url])
        result.append(
            AssetRecord(
                url=asset_url,
                local_path=local_path,
                status_code=status_code,
                content_type=content_type,
                size_bytes=size_bytes,
                pages_count=len(pages),
                pages=" | ".join(pages),
                error=err,
            )
        )
        if idx % 100 == 0:
            print(f"[assets] processed {idx}/{len(asset_to_pages)}")
        if delay_sec > 0:
            time.sleep(delay_sec)
    return result


def write_pages_csv(path: Path, rows: List[PageRecord]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["url", "status_code", "content_type", "title", "html_file", "error", "discovered_from"])
        for r in rows:
            w.writerow([r.url, r.status_code, r.content_type, r.title, r.html_file, r.error, r.discovered_from])


def write_links_csv(path: Path, rows: List[Tuple[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["from_url", "to_url"])
        for src, dst in rows:
            w.writerow([src, dst])


def write_assets_csv(path: Path, rows: List[AssetRecord]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            ["url", "local_path", "status_code", "content_type", "size_bytes", "pages_count", "pages", "error"]
        )
        for r in rows:
            w.writerow(
                [r.url, r.local_path, r.status_code, r.content_type, r.size_bytes, r.pages_count, r.pages, r.error]
            )


def build_asset_map(page_assets: Dict[str, Set[str]]) -> Dict[str, Set[str]]:
    asset_to_pages: Dict[str, Set[str]] = defaultdict(set)
    for page, assets in page_assets.items():
        for a in assets:
            asset_to_pages[a].add(page)
    return asset_to_pages


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Full donor crawl: pages + image/video assets.")
    parser.add_argument("--base-url", default="https://k-potolki.ru", help="Donor base URL")
    parser.add_argument(
        "--out-dir",
        default=f"artifacts/donor-full-pass-{date.today().isoformat()}",
        help="Output directory",
    )
    parser.add_argument("--timeout", type=int, default=40, help="HTTP timeout seconds")
    parser.add_argument("--delay", type=float, default=0.0, help="Delay between requests (sec)")
    parser.add_argument("--max-pages", type=int, default=5000, help="Crawl page cap")
    parser.add_argument(
        "--follow-links",
        action="store_true",
        help="Follow internal links discovered on pages (can expand crawl scope significantly)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    base_url = canonicalize_base_url(args.base_url)
    root_host = urlparse(base_url).netloc.lower()
    out_root = Path(args.out_dir)
    out_root.mkdir(parents=True, exist_ok=True)

    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
            )
        }
    )

    print(f"[init] base_url={base_url}")
    print(f"[init] out_dir={out_root}")

    seed_urls: Set[str] = set()
    seed_urls.add(base_url)

    sm_urls = fetch_sitemap_urls(session, base_url, root_host, timeout=args.timeout)
    print(f"[seed] sitemap urls: {len(sm_urls)}")
    seed_urls.update(sm_urls)

    ks_urls = fetch_karta_sajta_urls(session, base_url, root_host, timeout=args.timeout)
    print(f"[seed] karta-sajta urls: {len(ks_urls)}")
    seed_urls.update(ks_urls)

    seed_urls = {u for u in seed_urls if u}
    print(f"[seed] total unique seeds: {len(seed_urls)}")

    pages, links_graph, page_assets = crawl_pages(
        session=session,
        base_url=base_url,
        root_host=root_host,
        out_root=out_root,
        seed_urls=seed_urls,
        timeout=args.timeout,
        delay_sec=args.delay,
        max_pages=args.max_pages,
        follow_links=args.follow_links,
    )
    print(f"[crawl] pages visited: {len(pages)}")

    asset_to_pages = build_asset_map(page_assets)
    print(f"[crawl] unique media assets found: {len(asset_to_pages)}")
    assets = download_assets(
        session=session,
        out_root=out_root,
        asset_to_pages=asset_to_pages,
        timeout=args.timeout,
        delay_sec=args.delay,
    )
    print(f"[assets] download rows: {len(assets)}")

    pages_csv = out_root / "all_pages.csv"
    links_csv = out_root / "all_links.csv"
    assets_csv = out_root / "all_assets.csv"
    report_csv = out_root / "download_report.csv"
    summary_json = out_root / "summary.json"

    write_pages_csv(pages_csv, pages)
    write_links_csv(links_csv, links_graph)
    write_assets_csv(assets_csv, assets)
    write_assets_csv(report_csv, assets)

    ok_pages = sum(1 for p in pages if p.status_code == 200 and p.html_file)
    err_pages = sum(1 for p in pages if p.status_code != 200 or p.error)
    ok_assets = sum(1 for a in assets if a.status_code == 200 and a.local_path)
    err_assets = sum(1 for a in assets if a.status_code != 200 or a.error)

    summary = {
        "base_url": base_url,
        "date": date.today().isoformat(),
        "seeds_total": len(seed_urls),
        "pages_total": len(pages),
        "pages_ok": ok_pages,
        "pages_error": err_pages,
        "links_total": len(links_graph),
        "assets_total": len(assets),
        "assets_ok": ok_assets,
        "assets_error": err_assets,
        "output": {
            "all_pages_csv": str(pages_csv).replace("\\", "/"),
            "all_links_csv": str(links_csv).replace("\\", "/"),
            "all_assets_csv": str(assets_csv).replace("\\", "/"),
            "download_report_csv": str(report_csv).replace("\\", "/"),
        },
    }
    summary_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
