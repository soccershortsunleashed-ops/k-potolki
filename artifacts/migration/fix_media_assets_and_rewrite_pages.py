#!/usr/bin/env python3
"""Backfill missing media on target and rewrite page content links away from donor."""

from __future__ import annotations

import argparse
import csv
import hashlib
import mimetypes
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
from urllib.parse import quote, urljoin, urlparse, urlunparse

import requests
import urllib3
from bs4 import BeautifulSoup

from publish_batch_from_plan import build_content_from_html
from publish_batch_via_intec_module import (
    BITRIX_BASE,
    build_direct_module_edit_url,
    login,
    save_content_by_edit_url,
)

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

DONOR_BASE = "https://k-potolki.ru"
DONOR_HOST_RE = re.compile(r"(?:^|\\.)k-potolki\\.ru$", re.IGNORECASE)

FILEMAN_NEWFOLDER = BITRIX_BASE + "/bitrix/admin/fileman_newfolder.php"
FILEMAN_UPLOAD = BITRIX_BASE + "/bitrix/admin/fileman_file_upload.php"

MEDIA_FOLDER = "/upload/migr_media"
MEDIA_URL_PREFIX = "/upload/migr_media"

IGNORE_SCHEMES = ("mailto:", "tel:", "javascript:", "data:", "#")
MEDIA_EXTS = {
    ".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp", ".ico", ".avif",
    ".mp4", ".webm", ".mov", ".avi", ".m4v",
    ".mp3", ".wav", ".ogg",
    ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx",
    ".zip", ".rar", ".7z",
    ".css", ".js", ".woff", ".woff2", ".ttf", ".eot", ".otf",
}

RUNTIME_REWRITE_SCRIPT = """
<script id="donor-runtime-rewrite-v2">
(function () {
  var TARGET = 'https://k-potolki.intecwork1.ru';
  var RE_HOST = /^(?:[a-z0-9-]+\\.)?k-potolki\\.ru$/i;
  var ATTRS = ['href', 'src', 'poster', 'data-src', 'data-original', 'data-lazy-src', 'data-src-big', 'data-href'];

  function mapUrl(raw, attrName) {
    if (!raw) return raw;
    if (/^(mailto:|tel:|javascript:|data:|#)/i.test(raw)) return raw;
    try {
      var url = new URL(raw, TARGET + '/');
      var host = (url.hostname || '').toLowerCase();
      if (!RE_HOST.test(host)) return raw;

      var path = url.pathname || '/';
      var query = url.search || '';

      if (host === 'k-potolki.ru') {
        return TARGET + path + query;
      }

      var slug = host.replace(/\\.k-potolki\\.ru$/i, '');
      if (attrName === 'href') {
        if (path === '/' || path === '') {
          return TARGET + '/goroda/' + slug + '/natyazhnye-potolki-tseny/kalkulyator' + query;
        }
        return TARGET + '/goroda/' + slug + path + query;
      }

      return TARGET + path + query;
    } catch (e) {
      return raw;
    }
  }

  function rewriteNode(node) {
    if (!node || !node.getAttribute) return;
    for (var i = 0; i < ATTRS.length; i++) {
      var a = ATTRS[i];
      var v = node.getAttribute(a);
      if (!v) continue;
      var nv = mapUrl(v, a);
      if (nv && nv !== v) node.setAttribute(a, nv);
    }

    var srcset = node.getAttribute('srcset');
    if (srcset) {
      var parts = srcset.split(',');
      var changed = false;
      for (var j = 0; j < parts.length; j++) {
        var p = parts[j].trim();
        if (!p) continue;
        var bits = p.split(/\\s+/);
        if (!bits.length) continue;
        var nu = mapUrl(bits[0], 'srcset');
        if (nu !== bits[0]) {
          bits[0] = nu;
          parts[j] = bits.join(' ');
          changed = true;
        }
      }
      if (changed) node.setAttribute('srcset', parts.join(', '));
    }
  }

  function rewriteAll(root) {
    root = root || document;
    if (root.nodeType === 1) rewriteNode(root);
    var list = root.querySelectorAll ? root.querySelectorAll('*') : [];
    for (var i = 0; i < list.length; i++) rewriteNode(list[i]);
  }

  rewriteAll(document);

  var obs = new MutationObserver(function (muts) {
    for (var i = 0; i < muts.length; i++) {
      var m = muts[i];
      if (m.type === 'attributes' && m.target) {
        rewriteNode(m.target);
      }
      if (m.addedNodes && m.addedNodes.length) {
        for (var j = 0; j < m.addedNodes.length; j++) {
          var n = m.addedNodes[j];
          if (n && n.nodeType === 1) rewriteAll(n);
        }
      }
    }
  });

  obs.observe(document.documentElement || document.body, {
    childList: true,
    subtree: true,
    attributes: true,
    attributeFilter: ATTRS.concat(['srcset'])
  });
})();
</script>
""".strip()


@dataclass
class PageRow:
    old_url: str
    new_url: str
    target_path: str
    source_html_file: str


@dataclass
class CityRow:
    old_url: str
    new_url: str


class AssetCatalog:
    def __init__(self, csv_path: Path):
        self.root = csv_path.parent
        self.by_full: dict[str, Path] = {}
        self.by_no_query: dict[str, list[Path]] = {}
        self.by_basename: dict[str, list[tuple[str, Path]]] = {}

        with csv_path.open(encoding="utf-8", newline="") as f:
            r = csv.DictReader(f)
            for row in r:
                if (row.get("status_code") or "").strip() != "200":
                    continue
                url = (row.get("url") or "").strip()
                local = (row.get("local_path") or "").strip()
                if not url or not local:
                    continue
                fp = self.root / local
                if not fp.exists() or not fp.is_file():
                    continue

                self.by_full[url] = fp
                nu = drop_query(url)
                self.by_no_query.setdefault(nu, []).append(fp)
                base = Path(urlparse(nu).path).name.lower()
                if base:
                    self.by_basename.setdefault(base, []).append((url, fp))

    def resolve(self, donor_url: str) -> Path | None:
        if donor_url in self.by_full:
            return self.by_full[donor_url]
        nu = drop_query(donor_url)
        cand = self.by_no_query.get(nu)
        if cand:
            return cand[0]
        return None

    def resolve_by_basename(self, name: str) -> Path | None:
        cands = self.by_basename.get(name.lower(), [])
        if not cands:
            return None

        # Prefer original files over generated style variants.
        def score(item: tuple[str, Path]) -> tuple[int, int]:
            u = item[0]
            is_styles = 1 if "/styles/" in u else 0
            is_default_files = 0 if "/sites/default/files/" in u else 1
            return (is_styles, is_default_files)

        cands_sorted = sorted(cands, key=score)
        return cands_sorted[0][1]


class BitrixFileUploader:
    def __init__(self, session: requests.Session):
        self.s = session
        self.folder_cache: set[str] = set(["/", "/upload", MEDIA_FOLDER])
        self.public_exists_cache: set[str] = set()

    def ensure_media_folder(self) -> None:
        self.ensure_folder("/upload")
        self.ensure_folder(MEDIA_FOLDER)

    def ensure_folder(self, folder: str) -> None:
        folder = normalize_root_path(folder)
        if folder in self.folder_cache:
            return
        parts = [p for p in folder.strip("/").split("/") if p]
        cur = ""
        for part in parts:
            parent = cur or "/"
            cur = (cur + "/" + part) if cur else "/" + part
            if cur in self.folder_cache:
                continue
            self._mkdir(parent, part)
            self.folder_cache.add(cur)

    def _mkdir(self, parent: str, name: str) -> None:
        url = FILEMAN_NEWFOLDER
        g = self.s.get(
            url,
            params={"lang": "ru", "site": "s1", "path": parent},
            timeout=90,
            verify=False,
            allow_redirects=True,
        )
        g.raise_for_status()
        soup = BeautifulSoup(g.text, "html.parser")
        form = soup.find("form")
        if not form:
            raise RuntimeError(f"newfolder form not found for {parent}")

        data: dict[str, str] = {}
        for inp in form.find_all("input"):
            n = inp.get("name")
            if n and n not in data:
                data[n] = inp.get("value", "")

        data["site"] = "s1"
        data["lang"] = "ru"
        data["path"] = parent
        data["foldername"] = name
        data["save"] = "Y"
        for k in ["mkmenu", "mkindex", "toedit", "sectionname", "menuname", "ID", "bxfm_linked"]:
            if k in data:
                data[k] = ""

        action = form.get("action") or "/bitrix/admin/fileman_newfolder.php"
        post_url = urljoin(BITRIX_BASE, action)
        r = self.s.post(post_url, data=data, timeout=120, verify=False, allow_redirects=True)
        if r.status_code != 200:
            raise RuntimeError(f"mkdir failed {parent}/{name} http={r.status_code}")

    def upload_file(self, target_rel: str, source_fp: Path) -> str:
        target_rel = normalize_root_path(target_rel)
        folder = str(Path(target_rel).parent).replace("\\", "/")
        filename = Path(target_rel).name
        if folder == ".":
            folder = "/"

        public_url = BITRIX_BASE + target_rel
        if self._public_exists(public_url):
            return target_rel

        self.ensure_folder(folder)

        g = self.s.get(
            FILEMAN_UPLOAD,
            params={"lang": "ru", "site": "s1", "path": folder},
            timeout=90,
            verify=False,
            allow_redirects=True,
        )
        g.raise_for_status()
        soup = BeautifulSoup(g.text, "html.parser")
        form = soup.find("form", {"name": "ffilemanupload"}) or soup.find("form")
        if not form:
            raise RuntimeError(f"upload form not found for {folder}")

        data: dict[str, str] = {}
        for inp in form.find_all("input"):
            n = inp.get("name")
            if n and n not in data:
                data[n] = inp.get("value", "")

        data["site"] = "s1"
        data["lang"] = "ru"
        data["path"] = folder
        data["save"] = "Y"
        data["nums"] = "1"
        data["filename_1"] = filename
        data.pop("apply", None)
        data.pop("cancel", None)

        mime = mimetypes.guess_type(filename)[0] or "application/octet-stream"
        files = {"file_1": (filename, source_fp.read_bytes(), mime)}

        action = form.get("action") or "/bitrix/admin/fileman_file_upload.php"
        post_url = urljoin(BITRIX_BASE, action)
        r = self.s.post(post_url, data=data, files=files, timeout=180, verify=False, allow_redirects=True)
        if r.status_code != 200:
            raise RuntimeError(f"upload failed {target_rel} http={r.status_code}")

        if not self._public_exists(public_url):
            raise RuntimeError(f"uploaded but not reachable: {public_url}")

        return target_rel

    def _public_exists(self, url: str) -> bool:
        if url in self.public_exists_cache:
            return True
        try:
            h = self.s.head(url, timeout=30, verify=False, allow_redirects=True)
            if 200 <= h.status_code < 400:
                self.public_exists_cache.add(url)
                return True
            g = self.s.get(url, timeout=30, verify=False, allow_redirects=True)
            if 200 <= g.status_code < 400:
                self.public_exists_cache.add(url)
                return True
        except Exception:
            return False
        return False


class MigrationFixer:
    def __init__(
        self,
        session: requests.Session,
        uploader: BitrixFileUploader,
        catalog: AssetCatalog,
        old_to_new: dict[str, str],
        donor_timeout: int,
    ):
        self.s = session
        self.up = uploader
        self.catalog = catalog
        self.old_to_new = old_to_new
        self.donor_timeout = donor_timeout

        self.asset_map: dict[str, str] = {}
        self.asset_failures: dict[str, str] = {}
        self.download_cache_dir = Path("artifacts/migration/tmp_media_downloads")
        self.download_cache_dir.mkdir(parents=True, exist_ok=True)

    def resolve_media_to_local(self, raw_url: str, base_url: str) -> str | None:
        absu = absolutize_url(raw_url, base_url)
        if not absu:
            return None

        p = urlparse(absu)
        if not self._is_donor_host(p.netloc):
            return None
        if not self._looks_like_media(absu):
            return None

        normalized = normalize_asset_url(absu)
        if normalized in self.asset_map:
            return self.asset_map[normalized]
        if normalized in self.asset_failures:
            return None

        target_rel = self._target_media_path(normalized)

        source_fp = self.catalog.resolve(absu) or self.catalog.resolve(normalized)
        if source_fp is None:
            base_name = Path(urlparse(normalized).path).name
            if base_name:
                source_fp = self.catalog.resolve_by_basename(base_name)

        if source_fp is None:
            source_fp = self._download_from_donor(absu)
        if source_fp is None and absu != normalized:
            source_fp = self._download_from_donor(normalized)

        if source_fp is None:
            self.asset_failures[normalized] = "source_not_found"
            return None

        try:
            self.up.upload_file(target_rel, source_fp)
            self.asset_map[normalized] = target_rel
            return target_rel
        except Exception as exc:
            self.asset_failures[normalized] = str(exc)
            return None

    def rewrite_content(self, content_html: str) -> tuple[str, dict[str, int]]:
        soup = BeautifulSoup(content_html, "html.parser")

        # Remove source meta block to avoid donor backlink in migrated content.
        for bad in soup.select(".mi-meta"):
            bad.decompose()

        stats = {
            "media_rewritten": 0,
            "href_rewritten": 0,
            "donor_left": 0,
            "media_failed": 0,
        }

        url_attrs = ["src", "href", "poster", "data-src", "data-original", "data-lazy-src", "data-src-big"]

        for node in soup.select("*"):
            tag = (node.name or "").lower()

            for attr in url_attrs:
                if not node.has_attr(attr):
                    continue
                raw = (node.get(attr) or "").strip()
                if not raw or raw.lower().startswith(IGNORE_SCHEMES):
                    continue

                # Prefer media rewrite for non-anchor and media-like hrefs.
                if attr != "href" or tag in {"img", "video", "source", "script", "link", "iframe"} or looks_like_media_path(raw):
                    local = self.resolve_media_to_local(raw, DONOR_BASE)
                    if local:
                        node[attr] = local
                        stats["media_rewritten"] += 1
                        continue
                    elif self._is_donor_url(raw):
                        stats["media_failed"] += 1

                # Rewrite donor hyperlinks to target pages/host.
                if attr == "href":
                    rewritten = self.rewrite_donor_href(raw)
                    if rewritten and rewritten != raw:
                        node[attr] = rewritten
                        stats["href_rewritten"] += 1

            # srcset attrs
            for sattr in ["srcset", "data-srcset"]:
                if not node.has_attr(sattr):
                    continue
                val = node.get(sattr, "")
                parts = [x.strip() for x in val.split(",") if x.strip()]
                out_parts: list[str] = []
                changed = False
                for part in parts:
                    tokens = part.split()
                    if not tokens:
                        continue
                    media_url = tokens[0]
                    local = self.resolve_media_to_local(media_url, DONOR_BASE)
                    if local:
                        tokens[0] = local
                        changed = True
                    out_parts.append(" ".join(tokens))
                if changed:
                    node[sattr] = ", ".join(out_parts)
                    stats["media_rewritten"] += 1

            # inline style urls
            if node.has_attr("style"):
                style = node.get("style", "")

                def repl(m: re.Match[str]) -> str:
                    raw_inner = m.group(1).strip().strip("\"'")
                    local = self.resolve_media_to_local(raw_inner, DONOR_BASE)
                    if local:
                        stats["media_rewritten"] += 1
                        return f"url('{local}')"
                    return m.group(0)

                node["style"] = re.sub(r"url\(([^)]+)\)", repl, style, flags=re.IGNORECASE)

        out = str(soup)

        # Last-pass: if donor absolute URL remained, point it to target host at least.
        out2 = re.sub(r"https?://(?:[a-z0-9-]+\.)?k-potolki\.ru", BITRIX_BASE, out, flags=re.IGNORECASE)
        if out2 != out:
            stats["href_rewritten"] += 1
        out = out2

        if "donor-runtime-rewrite-v2" not in out:
            out = RUNTIME_REWRITE_SCRIPT + out

        stats["donor_left"] = len(re.findall(r"https?://(?:[a-z0-9-]+\.)?k-potolki\.ru", out, flags=re.IGNORECASE))
        return out, stats

    def rewrite_donor_href(self, raw: str) -> str | None:
        absu = absolutize_url(raw, DONOR_BASE)
        if not absu:
            return None
        p = urlparse(absu)
        if not self._is_donor_host(p.netloc):
            return None

        key = normalize_page_url(absu)
        if key in self.old_to_new:
            return self.old_to_new[key]

        # City subdomain fallback -> /goroda/<slug>/path
        host = (p.netloc or "").lower()
        if host.endswith(".k-potolki.ru") and host != "k-potolki.ru":
            slug = host[: -len(".k-potolki.ru")]
            path = p.path or "/"
            q = ("?" + p.query) if p.query else ""
            return f"{BITRIX_BASE}/goroda/{slug}{path}{q}"

        # Generic fallback to same path on target host.
        path = p.path or "/"
        q = ("?" + p.query) if p.query else ""
        return BITRIX_BASE + path + q

    def _download_from_donor(self, donor_url: str) -> Path | None:
        try:
            r = self.s.get(donor_url, timeout=self.donor_timeout, verify=False, allow_redirects=True)
            if r.status_code >= 400 or not r.content:
                return None
        except Exception:
            return None

        ext = Path(urlparse(donor_url).path).suffix.lower()
        h = hashlib.md5(donor_url.encode("utf-8")).hexdigest()[:16]
        fp = self.download_cache_dir / f"{h}{ext if ext else ''}"
        fp.write_bytes(r.content)
        return fp

    @staticmethod
    def _target_media_path(normalized_donor_url: str) -> str:
        p = urlparse(normalized_donor_url)
        basename = Path(p.path).name or "file"
        safe_basename = re.sub(r"[^A-Za-z0-9._-]", "_", basename)
        h = hashlib.md5(normalized_donor_url.encode("utf-8")).hexdigest()[:12]
        return f"{MEDIA_URL_PREFIX}/{h}_{safe_basename}"

    @staticmethod
    def _is_donor_host(netloc: str) -> bool:
        host = (netloc or "").split(":")[0].lower()
        return bool(DONOR_HOST_RE.search(host))

    def _is_donor_url(self, raw: str) -> bool:
        absu = absolutize_url(raw, DONOR_BASE)
        if not absu:
            return False
        p = urlparse(absu)
        return self._is_donor_host(p.netloc)

    @staticmethod
    def _looks_like_media(u: str) -> bool:
        p = urlparse(u)
        path = (p.path or "").lower()
        if path.startswith("/sites/") or path.startswith("/wp-content/"):
            return True
        if any(path.endswith(ext) for ext in MEDIA_EXTS):
            return True
        return False


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Fix media and rewrite donor links in target content")
    p.add_argument(
        "--plan",
        default="artifacts/migration-plan-2026-04-24/batch_plan.csv",
        help="Plan CSV",
    )
    p.add_argument(
        "--city-map",
        default="artifacts/migration-reports-2026-04-24/city-old-to-new-map-2026-04-24.csv",
        help="City old->new CSV",
    )
    p.add_argument(
        "--assets-csv",
        default="artifacts/donor-full-pass-2026-04-23-v2/all_assets.csv",
        help="Donor assets index CSV",
    )
    p.add_argument(
        "--report",
        default="artifacts/migration-reports-2026-04-24/media-fix-report-2026-04-24.csv",
        help="Output report CSV",
    )
    p.add_argument("--limit-plan", type=int, default=0)
    p.add_argument("--limit-city", type=int, default=0)
    p.add_argument("--donor-timeout", type=int, default=60)
    return p.parse_args()


def drop_query(u: str) -> str:
    p = urlparse(u)
    return urlunparse((p.scheme, p.netloc, p.path, p.params, "", ""))


def normalize_root_path(p: str) -> str:
    p = (p or "").strip().replace("\\", "/")
    if not p.startswith("/"):
        p = "/" + p
    p = re.sub(r"//+", "/", p)
    return p


def normalize_page_url(u: str) -> str:
    p = urlparse(u)
    path = p.path or "/"
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    return urlunparse((p.scheme.lower(), p.netloc.lower(), path, "", p.query, ""))


def absolutize_url(raw: str, base: str) -> str | None:
    raw = (raw or "").strip()
    if not raw:
        return None
    low = raw.lower()
    if low.startswith(IGNORE_SCHEMES):
        return None
    if raw.startswith("//"):
        return "https:" + raw
    if raw.startswith(("http://", "https://")):
        return raw
    return urljoin(base + "/", raw)


def looks_like_media_path(raw: str) -> bool:
    absu = absolutize_url(raw, DONOR_BASE)
    if not absu:
        return False
    p = urlparse(absu)
    path = (p.path or "").lower()
    if path.startswith("/sites/") or path.startswith("/wp-content/"):
        return True
    return any(path.endswith(ext) for ext in MEDIA_EXTS)


def load_plan_rows(path: Path, limit: int) -> list[PageRow]:
    out: list[PageRow] = []
    with path.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            old_url = (row.get("old_url") or "").strip()
            new_url = (row.get("new_url") or "").strip()
            target_path = (row.get("target_path") or "").strip()
            source_html_file = (row.get("source_html_file") or "").strip()
            if not old_url or not new_url or not target_path:
                continue
            out.append(PageRow(old_url, new_url, target_path, source_html_file))
    if limit > 0:
        out = out[:limit]
    return out


def load_city_rows(path: Path, limit: int) -> list[CityRow]:
    out: list[CityRow] = []
    with path.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            old_url = (row.get("old_url") or "").strip()
            new_url = (row.get("new_url") or "").strip()
            if old_url and new_url:
                out.append(CityRow(old_url, new_url))
    if limit > 0:
        out = out[:limit]
    return out


def build_old_to_new_map(plan_rows: Iterable[PageRow], city_rows: Iterable[CityRow]) -> dict[str, str]:
    m: dict[str, str] = {}
    for row in plan_rows:
        m[normalize_page_url(row.old_url)] = row.new_url.rstrip("/")
    for row in city_rows:
        m[normalize_page_url(row.old_url)] = row.new_url.rstrip("/")
    return m


def read_or_fetch_source(session: requests.Session, row: PageRow) -> str:
    if row.source_html_file:
        fp = Path(row.source_html_file)
        if fp.exists():
            return fp.read_text(encoding="utf-8", errors="ignore")
    r = session.get(row.old_url, timeout=60, verify=False, allow_redirects=True)
    r.raise_for_status()
    return r.text


def target_path_from_new_url(new_url: str) -> str:
    p = urlparse(new_url)
    path = p.path or "/"
    if path.endswith("/"):
        return path + "index.php"
    if path.endswith(".php"):
        return path
    return path + "/index.php"


def main() -> int:
    args = parse_args()

    plan_rows = load_plan_rows(Path(args.plan), args.limit_plan)
    city_rows = load_city_rows(Path(args.city_map), args.limit_city)
    old_to_new = build_old_to_new_map(plan_rows, city_rows)

    catalog = AssetCatalog(Path(args.assets_csv))

    report_rows: list[dict[str, str]] = []

    with requests.Session() as s:
        s.headers.update({"User-Agent": "Mozilla/5.0"})
        login(s)

        uploader = BitrixFileUploader(s)
        uploader.ensure_media_folder()

        fixer = MigrationFixer(s, uploader, catalog, old_to_new, args.donor_timeout)

        total = len(plan_rows) + len(city_rows)
        done = 0

        for row in plan_rows:
            done += 1
            status = "fail"
            err = ""
            media_rewritten = 0
            href_rewritten = 0
            donor_left = 0
            try:
                donor_html = read_or_fetch_source(s, row)
                content_html, _title = build_content_from_html(donor_html, row.old_url)
                fixed_html, stats = fixer.rewrite_content(content_html)
                media_rewritten = stats["media_rewritten"]
                href_rewritten = stats["href_rewritten"]
                donor_left = stats["donor_left"]

                edit_url = build_direct_module_edit_url(row.target_path, row.new_url)
                save = save_content_by_edit_url(s, edit_url, fixed_html)
                if save.status_code == 200 and "РћС€РёР±Рє" not in save.text:
                    status = "ok"
                else:
                    err = f"save_http={save.status_code}"
            except Exception as exc:
                err = str(exc)

            report_rows.append(
                {
                    "kind": "plan",
                    "old_url": row.old_url,
                    "new_url": row.new_url,
                    "status": status,
                    "media_rewritten": str(media_rewritten),
                    "href_rewritten": str(href_rewritten),
                    "donor_left": str(donor_left),
                    "error": err,
                }
            )
            print(f"[{done}/{total}] plan {row.new_url} -> {status} media={media_rewritten} donor_left={donor_left}")

        for row in city_rows:
            done += 1
            status = "fail"
            err = ""
            media_rewritten = 0
            href_rewritten = 0
            donor_left = 0
            try:
                r = s.get(row.old_url, timeout=60, verify=False, allow_redirects=True)
                r.raise_for_status()
                donor_html = r.text
                content_html, _title = build_content_from_html(donor_html, row.old_url)
                fixed_html, stats = fixer.rewrite_content(content_html)
                media_rewritten = stats["media_rewritten"]
                href_rewritten = stats["href_rewritten"]
                donor_left = stats["donor_left"]

                target_path = target_path_from_new_url(row.new_url)
                edit_url = build_direct_module_edit_url(target_path, row.new_url)
                save = save_content_by_edit_url(s, edit_url, fixed_html)
                if save.status_code == 200 and "РћС€РёР±Рє" not in save.text:
                    status = "ok"
                else:
                    err = f"save_http={save.status_code}"
            except Exception as exc:
                err = str(exc)

            report_rows.append(
                {
                    "kind": "city",
                    "old_url": row.old_url,
                    "new_url": row.new_url,
                    "status": status,
                    "media_rewritten": str(media_rewritten),
                    "href_rewritten": str(href_rewritten),
                    "donor_left": str(donor_left),
                    "error": err,
                }
            )
            print(f"[{done}/{total}] city {row.new_url} -> {status} media={media_rewritten} donor_left={donor_left}")

        report_path = Path(args.report)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        with report_path.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(
                f,
                fieldnames=[
                    "kind",
                    "old_url",
                    "new_url",
                    "status",
                    "media_rewritten",
                    "href_rewritten",
                    "donor_left",
                    "error",
                ],
            )
            w.writeheader()
            w.writerows(report_rows)

        asset_map_path = report_path.with_name(report_path.stem + "-asset-map.csv")
        with asset_map_path.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["donor_url", "target_path"]) 
            w.writeheader()
            for k, v in sorted(fixer.asset_map.items()):
                w.writerow({"donor_url": k, "target_path": v})

        asset_fail_path = report_path.with_name(report_path.stem + "-asset-failures.csv")
        with asset_fail_path.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["donor_url", "error"])
            w.writeheader()
            for k, v in sorted(fixer.asset_failures.items()):
                w.writerow({"donor_url": k, "error": v})

    ok = sum(1 for r in report_rows if r["status"] == "ok")
    fail = len(report_rows) - ok
    print(f"[done] pages total={len(report_rows)} ok={ok} fail={fail}")
    print(f"[done] report={args.report}")
    print(f"[done] asset_map={asset_map_path}")
    print(f"[done] asset_failures={asset_fail_path}")
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
