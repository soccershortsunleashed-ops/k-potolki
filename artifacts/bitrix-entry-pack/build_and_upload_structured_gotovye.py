import re
import sys
import csv
import base64
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

ROOT = Path(r"C:\Users\konst\Проекты\site_audit\Потолки")
FULL_DIRS = [
    ROOT / "artifacts" / "bitrix-entry-pack" / "full-html",
    ROOT / "artifacts" / "bitrix-entry-pack" / "full-html-b2",
]
OUT_DIR = ROOT / "artifacts" / "bitrix-entry-pack" / "structured-gotovye"
REPORT = ROOT / "artifacts" / "bitrix-entry-pack" / "structured-gotovye-upload-report.csv"
COOKIES_PATH = ROOT / "artifacts" / "bitrix-entry-pack" / "bitrix.cookies.txt"
BASE = "https://k-potolki.intecwork1.ru"
ADMIN = BASE + "/bitrix/admin"
LOGIN = ADMIN + "/index.php"
EDIT = ADMIN + "/public_file_edit.php"

USERNAME = "admin"
PASSWORD = "dTcyf05ghbikf"

STYLE = """<style>
.mi-wrap{max-width:1200px;margin:20px auto;padding:0 16px;font-family:Arial,sans-serif;color:#1d2a3b}
.mi-title{font-size:52px;font-weight:800;line-height:1.1;text-transform:uppercase;margin:10px 0 24px}
.mi-grid{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}
.mi-card{background:#f2f2f2;padding:26px}
.mi-price-row{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}
.mi-price{font-size:56px;font-weight:800}
.mi-btn{display:inline-block;background:#ef2b1c;color:#fff;text-decoration:none;padding:16px 40px;font-size:34px;font-weight:700}
.mi-inc-title{font-size:22px;margin:18px 0}
.mi-item,.mi-sep{font-size:36px;color:#ef2b1c}
.mi-sep{margin:0 8px}
.mi-hero-img{width:100%;height:auto;object-fit:cover;display:block}
.mi-intro{font-size:20px;line-height:1.5}
.mi-body{margin-top:28px;font-size:18px;line-height:1.55}
.mi-body img{max-width:100%;height:auto}
.mi-gallery{margin-top:18px;display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:10px}
.mi-gallery img{width:100%;height:86px;object-fit:cover;display:block;border:1px solid #ddd}
@media (max-width: 980px){.mi-grid{grid-template-columns:1fr}.mi-title{font-size:36px}.mi-price{font-size:42px}.mi-btn{font-size:26px}.mi-item,.mi-sep{font-size:28px}}
</style>"""


def abs_url(url: str) -> str:
    if not url:
        return ""
    u = url.strip()
    if u.startswith("http://") or u.startswith("https://") or u.startswith("data:"):
        return u
    return urljoin("https://k-potolki.ru/", u)


def clean_fragment_html(tag):
    if tag is None:
        return ""
    for bad in tag.select("script,style,noscript"):
        bad.decompose()
    # Rewrite images/links to absolute URLs.
    for t in tag.select("img[src]"):
        t["src"] = abs_url(t.get("src", ""))
    for t in tag.select("a[href]"):
        t["href"] = abs_url(t.get("href", ""))
    return "".join(str(x) for x in tag.contents).strip()


def parse_source(path: Path):
    html = path.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "html.parser")

    h1 = soup.select_one("#catalog-item-page h1")
    title = h1.get_text(" ", strip=True) if h1 else path.stem

    intro_node = soup.select_one(".field-name-field-short-body .field-item")
    intro_html = clean_fragment_html(intro_node)

    price_node = soup.select_one(".field-name-field-price-reshenia .field-item")
    price = price_node.get_text(" ", strip=True) if price_node else ""

    items = [x.get_text(" ", strip=True) for x in soup.select(".price_add_items_new .ref-title") if x.get_text(" ", strip=True)]

    body_node = soup.select_one(".field-name-body .field-item")
    body_html = clean_fragment_html(body_node)

    gallery_links = []
    for a in soup.select('a[data-fancybox-group="gallery-page"][href]'):
        href = abs_url(a.get("href", "").strip())
        if href and href not in gallery_links:
            gallery_links.append(href)

    hero = gallery_links[0] if gallery_links else ""

    return {
        "title": title,
        "intro_html": intro_html,
        "price": price,
        "items": items,
        "body_html": body_html,
        "hero": hero,
        "gallery": gallery_links,
    }


def build_structured(data: dict) -> str:
    items_html = ""
    for i, v in enumerate(data["items"]):
        if i > 0:
            items_html += "<span class='mi-sep'>+</span>"
        items_html += f"<span class='mi-item'>{v}</span>"

    gallery_html = ""
    if data["gallery"]:
        thumbs = []
        for src in data["gallery"][:12]:
            thumbs.append(f"<a href='{src}' target='_blank' rel='noopener'><img src='{src}' loading='lazy' alt='gallery' /></a>")
        gallery_html = "<div class='mi-gallery'>" + "".join(thumbs) + "</div>"

    return (
        STYLE
        + "\n<div class='mi-wrap'>"
        + f"\n  <h1 class='mi-title'>{data['title']}</h1>"
        + "\n  <div class='mi-grid'>"
        + f"\n    <div><img class='mi-hero-img' src='{data['hero']}' alt='{data['title']}' />{gallery_html}</div>"
        + "\n    <div>"
        + f"\n      <div class='mi-intro'>{data['intro_html']}</div>"
        + "\n      <div class='mi-card'>"
        + f"\n        <div class='mi-price-row'><div class='mi-price'>{data['price']}</div><a class='mi-btn' href='#call'>Заказать</a></div>"
        + "\n        <div class='mi-inc-title'>В стоимость входит:</div>"
        + f"\n        <div>{items_html}</div>"
        + "\n      </div>"
        + "\n    </div>"
        + "\n  </div>"
        + f"\n  <div class='mi-body'>{data['body_html']}</div>"
        + "\n</div>\n"
    )


def load_gotovye_files():
    out = []
    for d in FULL_DIRS:
        if not d.exists():
            continue
        for f in sorted(d.glob("gotovye-resheniya__*.content.html")):
            out.append(f)
    return out


def slug_from_file(p: Path) -> str:
    return p.name.replace("gotovye-resheniya__", "").replace(".content.html", "")


def login_get_sessid(session: requests.Session) -> str:
    # Open admin login page to initialize cookies
    session.get(LOGIN, timeout=60)
    data = {
        "AUTH_FORM": "Y",
        "TYPE": "AUTH",
        "USER_LOGIN": USERNAME,
        "USER_PASSWORD": PASSWORD,
        "USER_REMEMBER": "Y",
        "Login": "Войти",
    }
    r = session.post(LOGIN, data=data, timeout=60, allow_redirects=True)
    r.raise_for_status()

    # Open sample edit page and parse sessid
    probe = session.get(BASE + "/gotovye-resheniya/natyazhnoj-potolok-v-detskoj/?bxpublic=Y", timeout=60)
    probe.raise_for_status()
    m = re.search(r'name="sessid"\s+value="([a-zA-Z0-9]+)"', probe.text)
    if m:
        return m.group(1)

    # fallback endpoint
    r2 = session.get(ADMIN + "/public_file_edit.php?lang=ru&site=s1&path=/gotovye-resheniya/natyazhnoj-potolok-v-detskoj/index.php", timeout=60)
    m2 = re.search(r'name="sessid"\s+value="([a-zA-Z0-9]+)"', r2.text)
    if not m2:
        raise RuntimeError("Cannot extract sessid")
    return m2.group(1)


def upload_page(session: requests.Session, sessid: str, rel: str, content: str):
    rel = rel.strip("/")
    path = f"/{rel}/index.php"
    data = {
        "sessid": sessid,
        "lang": "ru",
        "site": "s1",
        "path": path,
        "filename": "index.php",
        "new": "N",
        "save": "Y",
        "apply": "",
        "bxpublic": "Y",
        "from_module": "fileman",
        "siteTemplateId": "",
        "template": "",
        "templateID": "",
        "subdialog": "Y",
        "mode": "public",
        "filesrc_pub": content,
    }
    r = session.post(EDIT, data=data, timeout=120)
    return r.status_code, r.text


def main():
    files = load_gotovye_files()
    if not files:
        print("No gotovye files found")
        return 1

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    rows = []
    with requests.Session() as s:
        s.headers.update({"User-Agent": "Mozilla/5.0"})
        sessid = login_get_sessid(s)

        for f in files:
            slug = slug_from_file(f)
            target_rel = f"gotovye-resheniya/{slug}"
            try:
                data = parse_source(f)
                structured = build_structured(data)

                out_file = OUT_DIR / f"{slug}.structured.html"
                out_file.write_text(structured, encoding="utf-8")

                code, resp = upload_page(s, sessid, target_rel, structured)
                ok = (code == 200) and ("Ошибка" not in resp)
                rows.append({
                    "slug": slug,
                    "target": BASE + "/" + target_rel + "/",
                    "status": "ok" if ok else "fail",
                    "http": str(code),
                    "hero": data["hero"],
                    "gallery_count": str(len(data["gallery"])),
                })
                print(f"{slug}: {'ok' if ok else 'fail'} ({code})")
            except Exception as e:
                rows.append({
                    "slug": slug,
                    "target": BASE + "/" + target_rel + "/",
                    "status": "fail",
                    "http": "",
                    "hero": "",
                    "gallery_count": "0",
                })
                print(f"{slug}: fail ({e})")

    with REPORT.open("w", encoding="utf-8", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=["slug", "target", "status", "http", "hero", "gallery_count"])
        w.writeheader()
        w.writerows(rows)

    print(f"Saved report: {REPORT}")
    print(f"Saved structured html in: {OUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
