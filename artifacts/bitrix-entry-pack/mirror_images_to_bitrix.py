import csv
import hashlib
import os
import re
from pathlib import Path
from urllib.parse import urlparse, urljoin

import requests
from bs4 import BeautifulSoup

ROOT = Path.cwd()
BASE = "https://k-potolki.intecwork1.ru"
UPLOAD_ENDPOINT = BASE + "/bitrix/admin/fileman_file_upload.php?lang=ru&site=s1&path=%2Fupload"
EDIT_ENDPOINT = BASE + "/bitrix/admin/public_file_edit.php"
ADMIN_URL = BASE + "/bitrix/admin/"
LOGIN_URL = BASE + "/bitrix/admin/?login=yes"
COOKIE_FILE = ROOT / "artifacts" / "bitrix-entry-pack" / "bitrix.cookies.txt"
TMP_DIR = ROOT / "artifacts" / "bitrix-entry-pack" / "_mirror_tmp"
REPORT = ROOT / "artifacts" / "bitrix-entry-pack" / "mirror-images-report.csv"
BITRIX_LOGIN = os.getenv("BITRIX_LOGIN", "admin")
BITRIX_PASSWORD = os.getenv("BITRIX_PASSWORD", "dTcyf05ghbikf")

HTML_SETS = [
    ROOT / "artifacts" / "bitrix-entry-pack" / "structured-remaining",
    ROOT / "artifacts" / "bitrix-entry-pack" / "structured-gotovye",
]

IMG_ATTRS = ["src", "data-src", "data-original", "data-lazy", "poster"]


def parse_cookie_jar(path: Path):
    jar = {}
    if not path.exists():
        return jar
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 7:
            continue
        name = parts[-2]
        value = parts[-1]
        jar[name] = value
    return jar


def mk_session():
    s = requests.Session()
    s.headers.update({"User-Agent": "Mozilla/5.0"})
    cookies = parse_cookie_jar(COOKIE_FILE)
    for k, v in cookies.items():
        s.cookies.set(k, v, domain="k-potolki.intecwork1.ru")
    sessid = login_and_get_sessid(s)
    return s, sessid


def login_and_get_sessid(session: requests.Session) -> str:
    session.get(ADMIN_URL, timeout=30)
    data = {
        "AUTH_FORM": "Y",
        "TYPE": "AUTH",
        "USER_LOGIN": BITRIX_LOGIN,
        "USER_PASSWORD": BITRIX_PASSWORD,
        "USER_REMEMBER": "Y",
        "Login": "Y",
    }
    session.post(LOGIN_URL, data=data, timeout=30, allow_redirects=True)
    r = session.get(ADMIN_URL, timeout=30)
    m = re.search(r'bitrix_sessid":"([a-f0-9]{8,64})"', r.text, flags=re.IGNORECASE)
    if not m:
        raise RuntimeError("Bitrix login failed: sessid not found")
    return m.group(1)


def normalize_url(url: str) -> str:
    if not url:
        return ""
    u = url.strip()
    if not u:
        return ""
    if u.startswith("data:"):
        return ""
    if u.startswith("//"):
        u = "https:" + u
    if u.startswith("/"):
        u = urljoin("https://k-potolki.ru", u)
    return u


def should_mirror(url: str) -> bool:
    if not url:
        return False
    p = urlparse(url)
    if p.scheme not in ("http", "https"):
        return False
    if p.netloc not in ("k-potolki.ru", "k-potolki.intecwork1.ru"):
        return False
    if p.path.startswith("/upload/"):
        return False
    return True


def file_ext_from_url(url: str) -> str:
    path = urlparse(url).path
    name = Path(path).name
    ext = Path(name).suffix.lower()
    if ext in (".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp", ".avif", ".mp4"):
        return ext
    return ".bin"


def safe_name(url: str) -> str:
    h = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
    base = Path(urlparse(url).path).name
    ext = Path(base).suffix.lower() or file_ext_from_url(url)
    stem = re.sub(r"[^a-zA-Z0-9_-]+", "_", Path(base).stem)[:40] or "asset"
    return f"migr_{stem}_{h}{ext}"


def try_download(session: requests.Session, url: str, out: Path) -> bool:
    candidates = [url]
    p = urlparse(url)
    if p.netloc == "k-potolki.intecwork1.ru" and p.path.startswith("/sites/default/files/"):
        candidates.append("https://k-potolki.ru" + p.path + (f"?{p.query}" if p.query else ""))
    for cand in candidates:
        try:
            r = session.get(cand, timeout=60, allow_redirects=True)
            if r.status_code == 200 and r.content:
                out.write_bytes(r.content)
                return True
        except Exception:
            pass
    return False


def upload_one(session: requests.Session, sessid: str, local_file: Path, filename: str) -> bool:
    data = {
        "sessid": sessid,
        "logical": "",
        "filter": "Y",
        "set_filter": "Y",
        "save": "Y",
        "nums": "1",
        "filename_1": filename,
    }
    with local_file.open("rb") as fp:
        files = {"file_1": (filename, fp)}
        r = session.post(UPLOAD_ENDPOINT, data=data, files=files, timeout=120, allow_redirects=False)
    return r.status_code in (200, 302)


def rewrite_srcset(srcset: str, mapper: dict) -> str:
    if not srcset:
        return srcset
    parts = []
    for item in srcset.split(","):
        chunk = item.strip()
        if not chunk:
            continue
        seg = chunk.split()
        if not seg:
            continue
        old = normalize_url(seg[0])
        seg[0] = mapper.get(old, seg[0])
        parts.append(" ".join(seg))
    return ", ".join(parts)


def rewrite_html(html_path: Path, mapper: dict) -> bool:
    src = html_path.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(src, "html.parser")
    changed = False

    for node in soup.select("*"):
        for attr in IMG_ATTRS:
            if node.has_attr(attr):
                old_raw = node.get(attr, "")
                old = normalize_url(old_raw)
                if old in mapper:
                    node[attr] = mapper[old]
                    changed = True
        if node.has_attr("srcset"):
            ns = rewrite_srcset(node.get("srcset", ""), mapper)
            if ns != node.get("srcset", ""):
                node["srcset"] = ns
                changed = True
        if node.has_attr("data-srcset"):
            ns = rewrite_srcset(node.get("data-srcset", ""), mapper)
            if ns != node.get("data-srcset", ""):
                node["data-srcset"] = ns
                changed = True
        if node.has_attr("style"):
            style = node.get("style", "")
            def _repl(m):
                raw = m.group(1).strip(" '\"")
                old = normalize_url(raw)
                return "url('" + mapper.get(old, raw) + "')"
            new_style = re.sub(r"url\(([^)]+)\)", _repl, style, flags=re.IGNORECASE)
            if new_style != style:
                node["style"] = new_style
                changed = True

    if changed:
        html_path.write_text(str(soup), encoding="utf-8")
    return changed


def publish_html(session: requests.Session, sessid: str, html_path: Path):
    name = html_path.name
    if html_path.parent.name == "structured-gotovye":
        slug = name.replace(".structured.html", "")
        rel = f"/gotovye-resheniya/{slug}/index.php"
    else:
        safe = name.replace(".structured.html", "")
        rel = "/" + safe.replace("__", "/") + "/index.php"

    content = html_path.read_text(encoding="utf-8", errors="ignore")
    data = {
        "sessid": sessid,
        "lang": "ru",
        "site": "s1",
        "path": rel,
        "filename": "index.php",
        "new": "N",
        "save": "Y",
        "bxpublic": "Y",
        "subdialog": "Y",
        "mode": "public",
        "filesrc_pub": content,
    }
    r = session.post(EDIT_ENDPOINT, data=data, timeout=120)
    return rel, r.status_code


def main():
    TMP_DIR.mkdir(parents=True, exist_ok=True)

    html_files = []
    for d in HTML_SETS:
        if d.exists():
            html_files.extend(sorted(d.glob("*.structured.html")))

    session, sessid = mk_session()

    urls = set()
    for p in html_files:
        txt = p.read_text(encoding="utf-8", errors="ignore")
        soup = BeautifulSoup(txt, "html.parser")
        for node in soup.select("*"):
            for attr in IMG_ATTRS:
                if node.has_attr(attr):
                    u = normalize_url(node.get(attr, ""))
                    if should_mirror(u):
                        urls.add(u)
            if node.has_attr("srcset"):
                for part in node.get("srcset", "").split(","):
                    u = normalize_url(part.strip().split(" ")[0] if part.strip() else "")
                    if should_mirror(u):
                        urls.add(u)
            if node.has_attr("data-srcset"):
                for part in node.get("data-srcset", "").split(","):
                    u = normalize_url(part.strip().split(" ")[0] if part.strip() else "")
                    if should_mirror(u):
                        urls.add(u)

    mapper = {}
    rows = []

    for idx, u in enumerate(sorted(urls), 1):
        fname = safe_name(u)
        local = TMP_DIR / fname
        ok_dl = try_download(session, u, local)
        if not ok_dl:
            rows.append({"url": u, "local_url": "", "status": "download_fail"})
            continue
        ok_up = upload_one(session, sessid, local, fname)
        if not ok_up:
            rows.append({"url": u, "local_url": "", "status": "upload_fail"})
            continue
        local_url = BASE + "/upload/" + fname
        mapper[u] = local_url
        rows.append({"url": u, "local_url": local_url, "status": "ok"})
        if idx % 20 == 0:
            print(f"mirrored {idx}/{len(urls)}")

    changed_files = []
    for p in html_files:
        if rewrite_html(p, mapper):
            changed_files.append(p)

    published = []
    for p in changed_files:
        rel, code = publish_html(session, sessid, p)
        published.append((rel, code))

    with REPORT.open("w", encoding="utf-8", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=["url", "local_url", "status"])
        w.writeheader()
        w.writerows(rows)

    print(f"urls total: {len(urls)}")
    print(f"mirrored ok: {len([r for r in rows if r['status']=='ok'])}")
    print(f"changed files: {len(changed_files)}")
    print(f"published: {len(published)}")
    for rel, code in published[:20]:
        print(f"{code} {rel}")
    print(f"report: {REPORT}")


if __name__ == "__main__":
    main()
