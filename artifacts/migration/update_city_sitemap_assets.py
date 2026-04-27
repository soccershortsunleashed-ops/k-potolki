#!/usr/bin/env python3
"""Update /karta-sajta with city links and publish /sitemap.xml."""

from __future__ import annotations

import argparse
import csv
import re
from datetime import date
from pathlib import Path
from urllib.parse import quote, urlparse
from xml.sax.saxutils import escape

import requests
from bs4 import BeautifulSoup

from publish_batch_via_intec_module import BITRIX_BASE, login

EDIT_SRC = BITRIX_BASE + "/bitrix/admin/public_file_edit_src.php"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Update city links in karta-sajta and sitemap.xml")
    p.add_argument(
        "--city-map",
        default="artifacts/migration-reports-2026-04-24/city-old-to-new-map-2026-04-24.csv",
        help="CSV old->new mapping for city pages",
    )
    p.add_argument(
        "--plan",
        default="artifacts/migration-plan-2026-04-24/batch_plan.csv",
        help="Batch plan with new_url column",
    )
    p.add_argument("--report", default="artifacts/qa/city-sitemap-update-2026-04-24.txt")
    return p.parse_args()


def fetch_edit_src(session: requests.Session, path: str) -> tuple[str, dict[str, str]]:
    url = f"{EDIT_SRC}?site=s1&path={quote(path, safe='')}&lang=ru"
    r = session.get(url, timeout=90, verify=False)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    ta = soup.find("textarea", {"name": "filesrc"})
    if not ta:
        raise RuntimeError(f"filesrc textarea not found for {path}")

    form: dict[str, str] = {}
    for inp in soup.find_all("input"):
        name = inp.get("name")
        if name:
            form[name] = inp.get("value", "")
    return ta.text, form


def save_edit_src(session: requests.Session, path: str, form: dict[str, str], content: str) -> requests.Response:
    data = dict(form)
    data["filesrc"] = content
    data["save"] = "Y"
    data.setdefault("lang", "ru")
    data.setdefault("site", "s1")
    if not data.get("path"):
        data["path"] = quote(path, safe="")
    if not data.get("filename"):
        data["filename"] = Path(path).name

    r = session.post(EDIT_SRC, data=data, timeout=180, verify=False, allow_redirects=True)
    return r


def normalize_url(u: str) -> str:
    u = (u or "").strip()
    if not u:
        return ""
    parsed = urlparse(u)
    if not parsed.scheme or not parsed.netloc:
        return ""
    path = parsed.path or "/"
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    return f"{parsed.scheme}://{parsed.netloc}{path}"


def load_city_rows(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    with path.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            new_url = normalize_url(row.get("new_url", ""))
            if not new_url:
                continue
            rows.append(
                {
                    "city_slug": row.get("city_slug", "").strip(),
                    "city_name": row.get("city_name", "").strip() or row.get("city_slug", "").strip(),
                    "new_url": new_url,
                }
            )
    rows.sort(key=lambda x: x["city_slug"])
    return rows


def load_main_urls(plan_path: Path) -> list[str]:
    out: set[str] = set()
    with plan_path.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            u = normalize_url(row.get("new_url", ""))
            if u:
                out.add(u)
    return sorted(out)


def build_city_section(city_rows: list[dict[str, str]]) -> str:
    lines = [
        "<!-- MIGR_CITY_SITEMAP_START -->",
        "<section class='mi-city-sitemap' style='margin-top:32px'>",
        "<h2>Страницы по городам</h2>",
        "<ul style='columns:3;column-gap:24px;list-style:disc;padding-left:20px'>",
    ]
    for row in city_rows:
        lines.append(
            f"<li style='break-inside:avoid;margin:0 0 6px'>"
            f"<a href='{row['new_url']}'>{escape(row['city_name'])}</a></li>"
        )
    lines += [
        "</ul>",
        "</section>",
        "<!-- MIGR_CITY_SITEMAP_END -->",
    ]
    return "\n".join(lines)


def upsert_city_section(content: str, section: str) -> str:
    patt = re.compile(
        r"<!-- MIGR_CITY_SITEMAP_START -->.*?<!-- MIGR_CITY_SITEMAP_END -->",
        re.DOTALL,
    )
    if patt.search(content):
        return patt.sub(section, content)

    footer_line = '<?require($_SERVER["DOCUMENT_ROOT"]."/bitrix/footer.php");?>'
    if footer_line in content:
        return content.replace(footer_line, section + "\n" + footer_line)
    return content + "\n\n" + section + "\n"


def build_sitemap_xml(urls: list[str]) -> str:
    today = date.today().isoformat()
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        priority = "1.0" if u.rstrip("/") == BITRIX_BASE.rstrip("/") else ("0.7" if "/goroda/" in u else "0.8")
        lines += [
            "  <url>",
            f"    <loc>{escape(u)}</loc>",
            f"    <lastmod>{today}</lastmod>",
            "    <changefreq>weekly</changefreq>",
            f"    <priority>{priority}</priority>",
            "  </url>",
        ]
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def has_save_error(text: str) -> bool:
    return ("Ошибка" in text) or ("РћС€РёР±Рє" in text)


def main() -> int:
    args = parse_args()
    city_rows = load_city_rows(Path(args.city_map))
    main_urls = load_main_urls(Path(args.plan))
    city_urls = [x["new_url"] for x in city_rows]
    all_urls = sorted(set(main_urls + city_urls + [normalize_url(BITRIX_BASE)]))

    with requests.Session() as s:
        s.headers.update({"User-Agent": "Mozilla/5.0"})
        login(s)

        # karta-sajta
        karta_content, karta_form = fetch_edit_src(s, "/karta-sajta/index.php")
        city_section = build_city_section(city_rows)
        karta_new = upsert_city_section(karta_content, city_section)
        karta_save = save_edit_src(s, "/karta-sajta/index.php", karta_form, karta_new)
        karta_ok = (karta_save.status_code == 200) and (not has_save_error(karta_save.text))

        # sitemap.xml
        sitemap_content, sitemap_form = fetch_edit_src(s, "/sitemap.xml")
        _ = sitemap_content  # not used; file may be new stub
        sitemap_xml = build_sitemap_xml(all_urls)
        sitemap_save = save_edit_src(s, "/sitemap.xml", sitemap_form, sitemap_xml)
        sitemap_ok = (sitemap_save.status_code == 200) and (not has_save_error(sitemap_save.text))

    report = Path(args.report)
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(
        "\n".join(
            [
                f"date={date.today().isoformat()}",
                f"city_rows={len(city_rows)}",
                f"main_urls={len(main_urls)}",
                f"sitemap_urls={len(all_urls)}",
                f"karta_save_http={karta_save.status_code}",
                f"karta_save_ok={int(karta_ok)}",
                f"sitemap_save_http={sitemap_save.status_code}",
                f"sitemap_save_ok={int(sitemap_ok)}",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    print(f"[done] city_rows={len(city_rows)}")
    print(f"[done] sitemap_urls={len(all_urls)}")
    print(f"[done] karta_ok={karta_ok} sitemap_ok={sitemap_ok}")
    print(f"[done] report={report}")
    return 0 if (karta_ok and sitemap_ok) else 1


if __name__ == "__main__":
    raise SystemExit(main())

