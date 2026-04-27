#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path
from typing import Iterable
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

TARGET_HOST = "k-potolki.intecwork1.ru"
IGNORE_SCHEMES = ("mailto:", "tel:", "javascript:", "data:")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Check target page and internal link health")
    p.add_argument("--plan", required=True, help="Path to batch_plan.csv")
    p.add_argument("--out-dir", default="artifacts/qa", help="Output directory")
    p.add_argument("--workers", type=int, default=16)
    p.add_argument("--timeout", type=int, default=25)
    return p.parse_args()


def build_session() -> requests.Session:
    s = requests.Session()
    s.headers.update({"User-Agent": "Mozilla/5.0 (LinkHealthBot/1.0)"})
    retry = Retry(
        total=2,
        connect=2,
        read=2,
        backoff_factor=0.3,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset(["HEAD", "GET"]),
    )
    adapter = HTTPAdapter(max_retries=retry, pool_connections=100, pool_maxsize=100)
    s.mount("http://", adapter)
    s.mount("https://", adapter)
    return s


def load_pages(plan_path: Path) -> list[str]:
    urls: set[str] = set()
    with plan_path.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            u = (row.get("new_url") or "").strip()
            if u:
                urls.add(u.rstrip("/"))
    return sorted(urls)


def fetch_page(session: requests.Session, url: str, timeout: int) -> dict:
    try:
        r = session.get(url, timeout=timeout, verify=False, allow_redirects=True)
        return {
            "url": url,
            "status": r.status_code,
            "final_url": r.url,
            "ok": 200 <= r.status_code < 400,
            "error": "",
            "html": r.text if "text/html" in (r.headers.get("Content-Type") or "") else "",
            "content_type": r.headers.get("Content-Type", ""),
        }
    except Exception as exc:
        return {
            "url": url,
            "status": 0,
            "final_url": "",
            "ok": False,
            "error": str(exc),
            "html": "",
            "content_type": "",
        }


def normalize_link(base_url: str, raw: str) -> str | None:
    if not raw:
        return None
    raw = raw.strip()
    if not raw or raw.startswith("#"):
        return None
    low = raw.lower()
    if low.startswith(IGNORE_SCHEMES):
        return None
    u = urljoin(base_url + "/", raw)
    parsed = urlparse(u)
    if parsed.scheme not in ("http", "https"):
        return None
    if parsed.netloc and parsed.netloc != TARGET_HOST:
        return None
    clean = parsed._replace(fragment="").geturl()
    clean = re.sub(r"(?<!:)//+", "/", clean)
    return clean


def extract_internal_links(page_url: str, html: str) -> set[str]:
    soup = BeautifulSoup(html, "html.parser")
    links: set[str] = set()

    attrs = [
        ("a", "href"),
        ("link", "href"),
        ("script", "src"),
        ("img", "src"),
        ("img", "srcset"),
        ("source", "src"),
        ("source", "srcset"),
        ("video", "src"),
        ("iframe", "src"),
    ]

    for tag, attr in attrs:
        for el in soup.find_all(tag):
            val = el.get(attr)
            if not val:
                continue
            if attr == "srcset":
                parts = [p.strip().split(" ")[0] for p in val.split(",") if p.strip()]
                for p in parts:
                    n = normalize_link(page_url, p)
                    if n:
                        links.add(n)
            else:
                n = normalize_link(page_url, val)
                if n:
                    links.add(n)

    return links


def check_link(session: requests.Session, url: str, timeout: int) -> dict:
    try:
        r = session.head(url, timeout=timeout, verify=False, allow_redirects=True)
        status = r.status_code
        final_url = r.url
        ct = r.headers.get("Content-Type", "")
        if status in (405, 403) or (status >= 400 and "text/html" in ct):
            g = session.get(url, timeout=timeout, verify=False, allow_redirects=True)
            status = g.status_code
            final_url = g.url
            ct = g.headers.get("Content-Type", ct)
        return {
            "url": url,
            "status": status,
            "final_url": final_url,
            "ok": 200 <= status < 400,
            "error": "",
            "content_type": ct,
        }
    except Exception as exc:
        return {
            "url": url,
            "status": 0,
            "final_url": "",
            "ok": False,
            "error": str(exc),
            "content_type": "",
        }


def write_csv(path: Path, rows: Iterable[dict], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def main() -> int:
    args = parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    pages = load_pages(Path(args.plan))
    if not pages:
        print("[err] no pages found")
        return 1

    session = build_session()

    page_results: list[dict] = []
    print(f"[step] checking pages: {len(pages)}")
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        fut_map = {ex.submit(fetch_page, session, u, args.timeout): u for u in pages}
        for i, fut in enumerate(as_completed(fut_map), 1):
            row = fut.result()
            page_results.append(row)
            if i % 25 == 0 or i == len(pages):
                print(f"  pages {i}/{len(pages)}")

    page_results.sort(key=lambda x: x["url"])

    internal_links: set[str] = set()
    page_link_rows: list[dict] = []
    for row in page_results:
        if not row["ok"] or not row["html"]:
            continue
        links = extract_internal_links(row["url"], row["html"])
        for lk in links:
            internal_links.add(lk)
            page_link_rows.append({"page_url": row["url"], "internal_link": lk})

    print(f"[step] checking internal links: {len(internal_links)}")
    link_results: list[dict] = []
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        fut_map = {ex.submit(check_link, session, u, args.timeout): u for u in sorted(internal_links)}
        total = len(fut_map)
        for i, fut in enumerate(as_completed(fut_map), 1):
            link_results.append(fut.result())
            if i % 100 == 0 or i == total:
                print(f"  links {i}/{total}")

    link_results.sort(key=lambda x: x["url"])

    today = date.today().isoformat()
    pages_file = out_dir / f"target-pages-health-{today}.csv"
    links_file = out_dir / f"target-internal-links-health-{today}.csv"
    broken_file = out_dir / f"target-broken-links-{today}.csv"
    map_file = out_dir / f"target-page-link-map-{today}.csv"

    write_csv(
        pages_file,
        (
            {
                "url": r["url"],
                "status": r["status"],
                "final_url": r["final_url"],
                "ok": int(r["ok"]),
                "content_type": r["content_type"],
                "error": r["error"],
            }
            for r in page_results
        ),
        ["url", "status", "final_url", "ok", "content_type", "error"],
    )

    write_csv(
        links_file,
        (
            {
                "url": r["url"],
                "status": r["status"],
                "final_url": r["final_url"],
                "ok": int(r["ok"]),
                "content_type": r["content_type"],
                "error": r["error"],
            }
            for r in link_results
        ),
        ["url", "status", "final_url", "ok", "content_type", "error"],
    )

    broken = [r for r in link_results if not r["ok"]]
    write_csv(
        broken_file,
        (
            {
                "url": r["url"],
                "status": r["status"],
                "final_url": r["final_url"],
                "error": r["error"],
            }
            for r in broken
        ),
        ["url", "status", "final_url", "error"],
    )

    write_csv(map_file, page_link_rows, ["page_url", "internal_link"])

    page_ok = sum(1 for r in page_results if r["ok"])
    page_fail = len(page_results) - page_ok
    link_ok = sum(1 for r in link_results if r["ok"])
    link_fail = len(link_results) - link_ok

    print(f"[done] pages: ok={page_ok} fail={page_fail} total={len(page_results)}")
    print(f"[done] links: ok={link_ok} fail={link_fail} total={len(link_results)}")
    print(f"[done] files: {pages_file}")
    print(f"[done] files: {links_file}")
    print(f"[done] files: {broken_file}")
    print(f"[done] files: {map_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
