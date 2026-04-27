#!/usr/bin/env python3
"""Upload missing media files to target by exact broken paths."""

from __future__ import annotations

import argparse
import csv
import hashlib
import mimetypes
import re
from pathlib import Path
from urllib.parse import quote, urljoin, urlparse, urlunparse

import requests
import urllib3
from bs4 import BeautifulSoup

from publish_batch_via_intec_module import BITRIX_BASE, login

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

DONOR_BASE = "https://k-potolki.ru"
FILEMAN_NEWFOLDER = BITRIX_BASE + "/bitrix/admin/fileman_newfolder.php"
FILEMAN_UPLOAD = BITRIX_BASE + "/bitrix/admin/fileman_file_upload.php"

MEDIA_EXTS = {
    ".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp", ".ico", ".avif",
    ".mp4", ".webm", ".mov", ".avi", ".m4v",
    ".mp3", ".wav", ".ogg",
    ".css", ".js", ".woff", ".woff2", ".ttf", ".eot", ".otf",
}

MIGR_RE = re.compile(r"/upload/migr_(.+)_([0-9a-f]{12})\.([a-z0-9]+)$", re.IGNORECASE)


class AssetCatalog:
    def __init__(self, csv_path: Path):
        self.root = csv_path.parent
        self.by_full: dict[str, Path] = {}
        self.by_noquery: dict[str, list[Path]] = {}
        self.by_basename: dict[str, list[tuple[str, Path]]] = {}

        with csv_path.open(encoding="utf-8", newline="") as f:
            r = csv.DictReader(f)
            for row in r:
                if (row.get("status_code") or "").strip() != "200":
                    continue
                u = (row.get("url") or "").strip()
                lp = (row.get("local_path") or "").strip()
                if not u or not lp:
                    continue
                fp = self.root / lp
                if not fp.exists() or not fp.is_file():
                    continue
                self.by_full[u] = fp
                nu = drop_query(u)
                self.by_noquery.setdefault(nu, []).append(fp)
                base = Path(urlparse(nu).path).name.lower()
                if base:
                    self.by_basename.setdefault(base, []).append((u, fp))

    @staticmethod
    def _score(item: tuple[str, Path]) -> tuple[int, int]:
        u = item[0]
        return (1 if "/styles/" in u else 0, 1 if "/sites/default/files/" not in u else 0)

    def resolve_exact(self, donor_url: str) -> Path | None:
        if donor_url in self.by_full:
            return self.by_full[donor_url]
        nu = drop_query(donor_url)
        c = self.by_noquery.get(nu)
        if c:
            return c[0]
        return None

    def resolve_by_basename(self, basename: str) -> Path | None:
        cands = self.by_basename.get(basename.lower(), [])
        if not cands:
            return None

        cands = sorted(cands, key=self._score)
        return cands[0][1]

    def resolve_by_stem_prefix(self, stem: str, ext: str) -> Path | None:
        stem = (stem or "").lower()
        ext = "." + ext.lower().lstrip(".")
        if not stem:
            return None

        cands: list[tuple[str, Path]] = []
        for base, items in self.by_basename.items():
            if Path(base).suffix.lower() != ext:
                continue
            if Path(base).stem.lower().startswith(stem):
                cands.extend(items)

        if not cands:
            sm = re.search(r"(\d+x\d+)$", stem)
            if sm:
                size = sm.group(1)
                for base, items in self.by_basename.items():
                    if Path(base).suffix.lower() != ext:
                        continue
                    if size in Path(base).stem.lower():
                        cands.extend(items)

        if not cands:
            return None
        cands = sorted(cands, key=self._score)
        return cands[0][1]


class BitrixFileUploader:
    def __init__(self, session: requests.Session):
        self.s = session
        self.folder_cache = {"/"}
        self.exist_cache: set[str] = set()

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
        g = self.s.get(
            FILEMAN_NEWFOLDER,
            params={"lang": "ru", "site": "s1", "path": parent},
            timeout=90,
            verify=False,
            allow_redirects=True,
        )
        g.raise_for_status()
        soup = BeautifulSoup(g.text, "html.parser")
        form = soup.find("form")
        if not form:
            raise RuntimeError(f"newfolder form not found: {parent}")

        data = {}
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
            raise RuntimeError(f"mkdir failed: {parent}/{name} http={r.status_code}")

    def public_exists(self, rel_path: str) -> bool:
        rel_path = normalize_root_path(rel_path)
        full = BITRIX_BASE + rel_path
        if full in self.exist_cache:
            return True
        try:
            h = self.s.head(full, timeout=25, verify=False, allow_redirects=True)
            if 200 <= h.status_code < 400:
                self.exist_cache.add(full)
                return True
            g = self.s.get(full, timeout=25, verify=False, allow_redirects=True)
            if 200 <= g.status_code < 400:
                self.exist_cache.add(full)
                return True
        except Exception:
            return False
        return False

    def upload(self, rel_path: str, source_file: Path) -> None:
        rel_path = normalize_root_path(rel_path)
        folder = str(Path(rel_path).parent).replace("\\", "/")
        if folder == ".":
            folder = "/"
        filename = Path(rel_path).name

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
            raise RuntimeError(f"upload form not found: {folder}")

        data = {}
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
        files = {"file_1": (filename, source_file.read_bytes(), mime)}

        action = form.get("action") or "/bitrix/admin/fileman_file_upload.php"
        post_url = urljoin(BITRIX_BASE, action)
        r = self.s.post(post_url, data=data, files=files, timeout=180, verify=False, allow_redirects=True)
        if r.status_code != 200:
            raise RuntimeError(f"upload failed: {rel_path} http={r.status_code}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Backfill missing media files")
    p.add_argument(
        "--broken-csv",
        default="artifacts/qa/target-broken-links-2026-04-24.csv",
        help="Broken links CSV",
    )
    p.add_argument(
        "--assets-csv",
        default="artifacts/donor-full-pass-2026-04-23-v2/all_assets.csv",
        help="Donor assets CSV",
    )
    p.add_argument(
        "--report",
        default="artifacts/migration-reports-2026-04-24/missing-media-upload-report-2026-04-24.csv",
        help="Output report CSV",
    )
    p.add_argument("--limit", type=int, default=0)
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


def looks_media_path(path: str) -> bool:
    p = path.lower()
    if p.startswith("/upload/") or p.startswith("/sites/") or p.startswith("/wp-content/"):
        return True
    ext = Path(p).suffix.lower()
    return ext in MEDIA_EXTS


def file_from_donor(session: requests.Session, donor_url: str, cache_dir: Path) -> Path | None:
    try:
        r = session.get(donor_url, timeout=60, verify=False, allow_redirects=True)
        if r.status_code >= 400 or not r.content:
            return None
    except Exception:
        return None

    p = urlparse(donor_url)
    ext = Path(p.path).suffix
    h = hashlib.md5(donor_url.encode("utf-8")).hexdigest()[:16]
    fp = cache_dir / f"{h}{ext}"
    fp.write_bytes(r.content)
    return fp


def resolve_source_for_path(path: str, catalog: AssetCatalog, session: requests.Session, cache_dir: Path) -> tuple[Path | None, str]:
    path = normalize_root_path(path)

    # Direct donor path mapping for /sites/* and /wp-content/* and generic files.
    donor_url = DONOR_BASE + path
    fp = catalog.resolve_exact(donor_url)
    if fp:
        return fp, donor_url

    # Special handling for migr_* names.
    m = MIGR_RE.search(path)
    if m:
        stem = m.group(1)
        ext = m.group(3)
        cand_stems = [stem]
        parts = stem.split("_")
        if len(parts) > 1 and parts[-1].isdigit():
            cand_stems.append("_".join(parts[:-1]))
        if len(parts) > 2 and parts[-1].isdigit() and parts[-2].isdigit():
            cand_stems.append("_".join(parts[:-2]))

        seen = set()
        for s in cand_stems:
            if not s or s in seen:
                continue
            seen.add(s)
            orig_name = f"{s}.{ext}"
            fp = catalog.resolve_by_basename(orig_name)
            if fp:
                return fp, f"basename:{orig_name}"
            fp = catalog.resolve_by_stem_prefix(s, ext)
            if fp:
                return fp, f"prefix:{s}.{ext}"

        # Try likely donor locations.
        candidates = [
            *(f"{DONOR_BASE}/sites/default/files/{s}.{ext}" for s in seen or cand_stems),
            *(f"{DONOR_BASE}/wp-content/uploads/2015/01/{s}.{ext}" for s in seen or cand_stems),
            *(f"{DONOR_BASE}/sites/all/themes/alma/images/{s}.{ext}" for s in seen or cand_stems),
        ]
        for cu in candidates:
            fpd = file_from_donor(session, cu, cache_dir)
            if fpd:
                return fpd, cu

    # favicon fallback
    if path == "/favicon.png":
        for base in ["favicon.png", "ico.png", "favicon.ico"]:
            fp = catalog.resolve_by_basename(base)
            if fp:
                return fp, f"basename:{base}"
        for cu in [f"{DONOR_BASE}/favicon.png", f"{DONOR_BASE}/favicon.ico"]:
            fpd = file_from_donor(session, cu, cache_dir)
            if fpd:
                return fpd, cu

    # Generic basename fallback
    basename = Path(path).name
    if basename:
        fp = catalog.resolve_by_basename(basename)
        if fp:
            return fp, f"basename:{basename}"

    # Last resort direct download
    fpd = file_from_donor(session, donor_url, cache_dir)
    if fpd:
        return fpd, donor_url

    return None, ""


def main() -> int:
    args = parse_args()

    broken_urls: list[str] = []
    with Path(args.broken_csv).open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            u = (row.get("url") or "").strip()
            if not u:
                continue
            broken_urls.append(u)

    paths = []
    for u in broken_urls:
        p = normalize_root_path(urlparse(u).path)
        if p == "/policy":
            continue
        if looks_media_path(p):
            paths.append(p)

    paths = sorted(set(paths))
    if args.limit > 0:
        paths = paths[: args.limit]

    catalog = AssetCatalog(Path(args.assets_csv))

    report: list[dict[str, str]] = []
    cache_dir = Path("artifacts/migration/tmp_media_downloads")
    cache_dir.mkdir(parents=True, exist_ok=True)

    with requests.Session() as s:
        s.headers.update({"User-Agent": "Mozilla/5.0"})
        login(s)
        up = BitrixFileUploader(s)

        total = len(paths)
        for i, path in enumerate(paths, 1):
            status = "fail"
            src_hint = ""
            err = ""
            try:
                if up.public_exists(path):
                    status = "exists"
                else:
                    src_fp, src_hint = resolve_source_for_path(path, catalog, s, cache_dir)
                    if not src_fp:
                        err = "source_not_found"
                    else:
                        up.upload(path, src_fp)
                        if up.public_exists(path):
                            status = "ok"
                        else:
                            err = "uploaded_but_still_missing"
            except Exception as exc:
                err = str(exc)

            report.append(
                {
                    "path": path,
                    "status": status,
                    "source": src_hint,
                    "error": err,
                }
            )
            print(f"[{i}/{total}] {path} -> {status}{(' err='+err) if err else ''}")

    report_path = Path(args.report)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    with report_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["path", "status", "source", "error"])
        w.writeheader()
        w.writerows(report)

    ok = sum(1 for r in report if r["status"] in {"ok", "exists"})
    fail = len(report) - ok
    print(f"[done] total={len(report)} ok_or_exists={ok} fail={fail}")
    print(f"[done] report={report_path}")
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
