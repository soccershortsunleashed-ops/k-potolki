from pathlib import Path
from urllib.parse import urljoin, urlparse
import re

from bs4 import BeautifulSoup

ROOT = Path(r"C:\Users\konst\Проекты\site_audit\Потолки")
IN_DIRS = [
    ROOT / "artifacts" / "bitrix-entry-pack" / "full-html",
    ROOT / "artifacts" / "bitrix-entry-pack" / "full-html-b2",
]
OUT_DIR = ROOT / "artifacts" / "bitrix-entry-pack" / "structured-remaining"

INCLUDE_PREFIXES = (
    "po-materialu__",
    "po-oformleniyu__",
    "natyazhnye-potolki-tseny__",
)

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
.mi-extra{margin-top:22px}
.mi-gallery img{width:100%;height:140px;object-fit:cover;display:block;border:1px solid #ddd}

/* Legacy blocks imported from source site (calculator, benefits, price tables, steps). */
.mi-extra .catalog-item-row{margin:24px 0}
.mi-extra .catalog-item-row.grey{background:#efefef;padding:24px 18px}
.mi-extra .flex{display:grid;grid-template-columns:1.2fr 1fr;gap:24px}
.mi-extra .raschet-form{background:#fff;border:1px solid #ddd;padding:16px}
.mi-extra .calculator_title_2{font-weight:700;margin:0 0 8px}
.mi-extra .webform-client-form .form-item{margin-bottom:10px}
.mi-extra .webform-client-form label{display:block;font-size:14px;margin-bottom:6px}
.mi-extra .webform-client-form input[type="text"],
.mi-extra .webform-client-form input[type="tel"]{width:100%;padding:10px 12px;border:1px solid #cfcfcf}
.mi-extra .webform-client-form .form-submit{background:#ef2b1c;color:#fff;border:0;padding:10px 16px;font-weight:700;cursor:pointer}
.mi-extra .advant h2,
.mi-extra .tab_price h2,
.mi-extra .content__howweworks_title h2{text-align:center;text-transform:uppercase}
.mi-extra .benefits-block{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:14px 0}
.mi-extra .benefit-item{background:#fff;border:1px solid #e3e3e3;padding:12px;text-align:center}
.mi-extra .benefit-item .icon img{max-width:48px;height:auto}
.mi-extra .tab_price .menu{list-style:none;padding:0;margin:0 0 14px;display:flex;gap:8px}
.mi-extra .tab_price .menu li{background:#fff;border:1px solid #ddd;padding:8px 12px}
.mi-extra .tab_price .table{width:100%;border:1px solid #ddd;border-bottom:0;margin-bottom:18px;background:#fff}
.mi-extra .tab_price .rowr{display:grid;grid-template-columns:2fr 1fr 1fr 1fr}
.mi-extra .tab_price .rowr .cell{border-bottom:1px solid #ddd;padding:10px}
.mi-extra .tab_price .rowr.header .cell{background:#f7f7f7;font-weight:700}
.mi-extra .content__howweworks_items{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.mi-extra .howweworks_item{background:#fff;border:1px solid #e3e3e3;padding:12px;text-align:center}
.mi-extra .howweworks_item__icon img{max-width:56px;height:auto}
@media (max-width: 1100px){
  .mi-extra .benefits-block{grid-template-columns:repeat(2,minmax(0,1fr))}
  .mi-extra .content__howweworks_items{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width: 980px){
  .mi-extra .flex{grid-template-columns:1fr}
  .mi-extra .tab_price .rowr{grid-template-columns:1fr}
  .mi-extra .benefits-block{grid-template-columns:1fr}
  .mi-extra .content__howweworks_items{grid-template-columns:1fr}
}
@media (max-width: 980px){.mi-grid{grid-template-columns:1fr}.mi-title{font-size:36px}.mi-price{font-size:42px}.mi-btn{font-size:26px}.mi-item,.mi-sep{font-size:28px}}
</style>"""


def to_source_media_url(url: str) -> str:
    if not url:
        return ""
    u = url.strip()
    if not u:
        return ""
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


def rewrite_srcset(value: str) -> str:
    if not value:
        return value
    out = []
    for item in value.split(","):
        chunk = item.strip()
        if not chunk:
            continue
        parts = chunk.split()
        if not parts:
            continue
        parts[0] = to_source_media_url(parts[0])
        out.append(" ".join(parts))
    return ", ".join(out)


def normalize_media_attrs(scope):
    media_attrs = ["src", "data-src", "data-original", "data-lazy", "poster"]
    for node in scope.select("*"):
        for attr in media_attrs:
            if node.has_attr(attr):
                node[attr] = to_source_media_url(node.get(attr, ""))
        if node.has_attr("srcset"):
            node["srcset"] = rewrite_srcset(node.get("srcset", ""))
        if node.has_attr("data-srcset"):
            node["data-srcset"] = rewrite_srcset(node.get("data-srcset", ""))
        if node.has_attr("style"):
            style_val = node.get("style", "")

            def _url_repl(m):
                raw = m.group(1).strip(" '\"")
                return "url('" + to_source_media_url(raw) + "')"

            node["style"] = re.sub(r"url\(([^)]+)\)", _url_repl, style_val, flags=re.IGNORECASE)


def clean_fragment_html(tag):
    if tag is None:
        return ""
    for bad in tag.select("script,style,noscript"):
        bad.decompose()
    normalize_media_attrs(tag)
    for t in tag.select("a[href]"):
        t["href"] = abs_url(t.get("href", ""))
    return "".join(str(x) for x in tag.contents).strip()


def pick_intro(soup: BeautifulSoup) -> str:
    for sel in [
        ".field-name-field-short-body .field-item",
        "#catalog-item-page .top-right [itemprop='description'] .field-item",
        "#catalog-item-page .top-right [itemprop='description']",
        "#catalog-item-page .top-right p",
    ]:
        n = soup.select_one(sel)
        if n:
            html = clean_fragment_html(n)
            if html:
                return html
    return ""


def pick_price(soup: BeautifulSoup) -> str:
    for sel in [
        ".field-name-field-price-reshenia .field-item",
        ".field-name-field-top-price .field-item",
        "#catalog-item-page .price .ot",
        "#catalog-item-page [itemprop='price']",
    ]:
        n = soup.select_one(sel)
        if n:
            txt = n.get_text(" ", strip=True)
            if txt:
                return txt
    return ""


def parse_source(path: Path):
    soup = BeautifulSoup(path.read_text(encoding="utf-8", errors="ignore"), "html.parser")

    h1 = soup.select_one("#catalog-item-page h1") or soup.select_one("h1")
    title = h1.get_text(" ", strip=True) if h1 else path.stem

    video_src = ""
    video_source = soup.select_one(".top-left video source[src]")
    if video_source:
        video_src = to_source_media_url(video_source.get("src", "").strip())

    intro_html = pick_intro(soup)
    price = pick_price(soup)

    items = [x.get_text(" ", strip=True) for x in soup.select(".price_add_items_new .ref-title") if x.get_text(" ", strip=True)]

    body_node = soup.select_one(".field-name-body .field-item")
    body_html = clean_fragment_html(body_node)

    # Pull all rows after main body row: calculator, additional text, benefits, tables, etc.
    extra_rows_html = ""
    catalog_page = soup.select_one("#catalog-item-page")
    if catalog_page:
        top_rows = []
        for child in catalog_page.find_all("div", recursive=False):
            cls = child.get("class", [])
            if "row" in cls and "catalog-item-row" in cls:
                top_rows.append(child)
        body_idx = -1
        for idx, row in enumerate(top_rows):
            if row.select_one(".field-name-body"):
                body_idx = idx
                break
        if body_idx >= 0 and body_idx + 1 < len(top_rows):
            parts = []
            for row in top_rows[body_idx + 1:]:
                row_clone = BeautifulSoup(str(row), "html.parser")
                for bad in row_clone.select("script,style"):
                    bad.decompose()
                normalize_media_attrs(row_clone)
                for t in row_clone.select("a[href],link[href]"):
                    t["href"] = abs_url(t.get("href", ""))
                parts.append(str(row_clone))
            extra_rows_html = "\n".join(parts).strip()

    gallery = []
    seen = set()
    gallery_anchors = soup.select("div.row.catalog-item-row.grey a.fancybox[href]")
    if not gallery_anchors:
        gallery_anchors = soup.select("a.fancybox[href]")
    for a in gallery_anchors:
        full_url = to_source_media_url(a.get("href", "").strip())
        thumb_img = a.select_one("img[src]")
        thumb_url = to_source_media_url(thumb_img.get("src", "").strip()) if thumb_img else full_url
        if full_url and full_url not in seen:
            seen.add(full_url)
            gallery.append({"full": full_url, "thumb": thumb_url})

    hero = gallery[0]["full"] if gallery else ""
    if not hero:
        top_img = soup.select_one(".top-left img[src]")
        if top_img:
            hero = to_source_media_url(top_img.get("src", "").strip())

    return title, intro_html, price, items, body_html, extra_rows_html, video_src, hero, gallery


def build(title, intro, price, items, body, extra_rows_html, video_src, hero, gallery):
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
        + (f"\n  <div class='mi-extra'>{extra_rows_html}</div>" if extra_rows_html else "")
        + "\n</div>\n"
    )


def rel_path_from_name(name: str) -> str:
    stem = name.replace(".content.html", "")
    return stem.replace("__", "/")


OUT_DIR.mkdir(parents=True, exist_ok=True)
count = 0
for d in IN_DIRS:
    if not d.exists():
        continue
    for f in sorted(d.glob("*.content.html")):
        n = f.name
        if not n.startswith(INCLUDE_PREFIXES):
            continue
        title, intro, price, items, body, extra_rows_html, video_src, hero, gallery = parse_source(f)
        html = build(title, intro, price, items, body, extra_rows_html, video_src, hero, gallery)
        rel = rel_path_from_name(n)
        safe = rel.replace("/", "__")
        (OUT_DIR / f"{safe}.structured.html").write_text(html, encoding="utf-8")
        print(rel)
        count += 1
print(f"done: {count}")
