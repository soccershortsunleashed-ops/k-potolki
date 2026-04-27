from pathlib import Path
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

ROOT = Path(r"C:\Users\konst\Проекты\site_audit\Потолки")
FULL_DIRS = [
    ROOT / "artifacts" / "bitrix-entry-pack" / "full-html",
    ROOT / "artifacts" / "bitrix-entry-pack" / "full-html-b2",
]
OUT_DIR = ROOT / "artifacts" / "bitrix-entry-pack" / "structured-gotovye"

STYLE = """<style>
.mi-wrap{max-width:1200px;margin:20px auto;padding:0 16px;font-family:Arial,sans-serif;color:#1d2a3b}
.mi-title{font-size:52px;font-weight:800;line-height:1.1;text-transform:uppercase;margin:10px 0 24px}
.mi-grid{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}
.mi-card{background:#f2f2f2;padding:26px}
.mi-media video{width:100%;height:auto;display:block;background:#111}
.mi-price-row{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}
.mi-price{font-size:56px;font-weight:800}
.mi-btn{display:inline-block;background:#ef2b1c;color:#fff;text-decoration:none;padding:16px 40px;font-size:34px;font-weight:700}
.mi-inc-title{font-size:22px;margin:18px 0}
.mi-item,.mi-sep{font-size:36px;color:#ef2b1c}
.mi-sep{margin:0 8px}
.mi-hero-img{width:100%;height:auto;object-fit:cover;display:block}
.mi-intro{font-size:20px;line-height:1.5}
.mi-gallery-wrap{margin-top:26px;padding:18px;background:#efefef}
.mi-gallery-track{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.mi-body{margin-top:28px;font-size:18px;line-height:1.55}
.mi-body img{max-width:100%;height:auto}
.mi-gallery img{width:100%;height:140px;object-fit:cover;display:block;border:1px solid #ddd}
@media (max-width: 980px){.mi-grid{grid-template-columns:1fr}.mi-title{font-size:36px}.mi-price{font-size:42px}.mi-btn{font-size:26px}.mi-item,.mi-sep{font-size:28px}}
</style>"""


def to_source_media_url(url: str) -> str:
    if not url:
        return ""
    u = url.strip()
    if u.startswith("data:"):
        return u
    abs_u = u if u.startswith(("http://", "https://")) else urljoin("https://k-potolki.ru/", u)
    p = urlparse(abs_u)
    return f"https://k-potolki.ru{p.path}" + (f"?{p.query}" if p.query else "")


def abs_url(url: str) -> str:
    if not url:
        return ""
    u = url.strip()
    if u.startswith(("http://", "https://", "data:")):
        return u
    return urljoin("https://k-potolki.ru/", u)


def clean_fragment_html(tag):
    if tag is None:
        return ""
    for bad in tag.select("script,style,noscript"):
        bad.decompose()
    for t in tag.select("img[src]"):
        t["src"] = abs_url(t.get("src", ""))
    for t in tag.select("a[href]"):
        t["href"] = abs_url(t.get("href", ""))
    return "".join(str(x) for x in tag.contents).strip()


def parse_source(path: Path):
    soup = BeautifulSoup(path.read_text(encoding="utf-8", errors="ignore"), "html.parser")
    h1 = soup.select_one("#catalog-item-page h1")
    title = h1.get_text(" ", strip=True) if h1 else path.stem

    video_src = ""
    video_source = soup.select_one(".top-left video source[src]")
    if video_source:
        video_src = to_source_media_url(video_source.get("src", "").strip())

    intro_node = soup.select_one(".field-name-field-short-body .field-item")
    intro_html = clean_fragment_html(intro_node)

    price_node = soup.select_one(".field-name-field-price-reshenia .field-item")
    price = price_node.get_text(" ", strip=True) if price_node else ""

    items = [x.get_text(" ", strip=True) for x in soup.select(".price_add_items_new .ref-title") if x.get_text(" ", strip=True)]

    body_node = soup.select_one(".field-name-body .field-item")
    body_html = clean_fragment_html(body_node)

    gallery = []
    seen = set()
    for a in soup.select('a[data-fancybox-group="gallery-page"][href]'):
        full_url = to_source_media_url(a.get("href", "").strip())
        thumb_img = a.select_one("img[src]")
        thumb_url = to_source_media_url(thumb_img.get("src", "").strip()) if thumb_img else full_url
        if full_url and full_url not in seen:
            seen.add(full_url)
            gallery.append({"full": full_url, "thumb": thumb_url})

    hero = gallery[0]["full"] if gallery else ""
    return title, intro_html, price, items, body_html, video_src, hero, gallery


def build(title, intro, price, items, body, video_src, hero, gallery):
    items_html = ""
    for i, v in enumerate(items):
        if i > 0:
            items_html += "<span class='mi-sep'>+</span>"
        items_html += f"<span class='mi-item'>{v}</span>"

    media_html = ""
    if video_src:
        media_html = (
            "<div class='mi-media'><video autoplay muted loop playsinline controls preload='metadata'>"
            f"<source src='{video_src}' type='video/mp4' />"
            "</video></div>"
        )
    elif hero:
        media_html = f"<div class='mi-media'><img class='mi-hero-img' src='{hero}' alt='{title}' /></div>"

    thumbs = "".join([
        f"<a href='{g['full']}' target='_blank' rel='noopener'><img src='{g['thumb']}' loading='lazy' alt='gallery' /></a>"
        for g in gallery
    ])
    gallery_html = f"<div class='mi-gallery-wrap'><div class='mi-gallery mi-gallery-track'>{thumbs}</div></div>" if thumbs else ""

    return (
        STYLE
        + "\n<div class='mi-wrap'>"
        + f"\n  <h1 class='mi-title'>{title}</h1>"
        + "\n  <div class='mi-grid'>"
        + f"\n    <div>{media_html}</div>"
        + "\n    <div>"
        + f"\n      <div class='mi-intro'>{intro}</div>"
        + "\n      <div class='mi-card'>"
        + f"\n        <div class='mi-price-row'><div class='mi-price'>{price}</div><a class='mi-btn' href='#call'>Заказать</a></div>"
        + "\n        <div class='mi-inc-title'>В стоимость входит:</div>"
        + f"\n        <div>{items_html}</div>"
        + "\n      </div>"
        + "\n    </div>"
        + "\n  </div>"
        + f"\n  {gallery_html}"
        + f"\n  <div class='mi-body'>{body}</div>"
        + "\n</div>\n"
    )


OUT_DIR.mkdir(parents=True, exist_ok=True)
for d in FULL_DIRS:
    if not d.exists():
        continue
    for f in sorted(d.glob("gotovye-resheniya__*.content.html")):
        slug = f.name.replace("gotovye-resheniya__", "").replace(".content.html", "")
        title, intro, price, items, body, video_src, hero, gallery = parse_source(f)
        html = build(title, intro, price, items, body, video_src, hero, gallery)
        (OUT_DIR / f"{slug}.structured.html").write_text(html, encoding="utf-8")
        print(slug)
print("done")
