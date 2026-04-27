#!/usr/bin/env python3
"""Fix sitemap.xml and robots.txt as real root files in Bitrix."""

from __future__ import annotations

import argparse
import re
from datetime import date, datetime
from pathlib import Path
from urllib.parse import quote, urljoin

import requests
import urllib3
from bs4 import BeautifulSoup

from publish_batch_via_intec_module import BITRIX_BASE, login
from update_city_sitemap_assets import build_sitemap_xml, load_city_rows, load_main_urls, normalize_url

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

EDIT_SRC = BITRIX_BASE + "/bitrix/admin/public_file_edit_src.php"
FILE_EDIT = BITRIX_BASE + "/bitrix/admin/fileman_file_edit.php"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Fix root sitemap.xml and robots.txt")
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
    p.add_argument(
        "--report",
        default=f"artifacts/qa/sitemap-robots-fix-{date.today().isoformat()}.txt",
        help="Output report path",
    )
    return p.parse_args()


def has_error(text: str) -> bool:
    markers = [
        "РћС€РёР±Рє",
        "РќРµ СѓРґР°Р»РѕСЃСЊ",
        "already exists",
        "Permission denied",
    ]
    return any(x in text for x in markers)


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
        if name and name not in form:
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
    return session.post(EDIT_SRC, data=data, timeout=180, verify=False, allow_redirects=True)


def remove_htaccess_aliases(content: str) -> str:
    patt = re.compile(
        r"# MIGR_SITEMAP_ROBOTS_ALIAS_START.*?# MIGR_SITEMAP_ROBOTS_ALIAS_END",
        re.DOTALL,
    )
    cleaned = patt.sub("", content)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned


def rename_item(session: requests.Session, parent_path: str, item_name: str, new_name: str) -> requests.Response:
    url = (
        f"{BITRIX_BASE}/bitrix/admin/fileman_rename.php"
        f"?lang=ru&path={quote(parent_path, safe='')}&site=s1&files[]={quote(item_name, safe='')}"
    )
    r = session.get(url, timeout=90, verify=False, allow_redirects=True)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    form = soup.find("form")
    if not form:
        raise RuntimeError(f"rename form not found for {item_name}")

    data: dict[str, str] = {}
    for inp in form.find_all("input"):
        name = inp.get("name")
        if name:
            data[name] = inp.get("value", "")
    if "filename[0]" not in data:
        raise RuntimeError(f"filename[0] missing for {item_name}")
    data["filename[0]"] = new_name

    action = form.get("action") or "fileman_rename.php"
    post_url = urljoin(BITRIX_BASE + "/bitrix/admin/", action)
    if "site=" not in post_url:
        sep = "&" if "?" in post_url else "?"
        post_url = post_url + sep + "site=s1"
    return session.post(post_url, data=data, timeout=120, verify=False, allow_redirects=True)


def save_root_file(session: requests.Session, filename: str, content: str) -> requests.Response:
    # fileman_file_edit uses `path` as directory, filename is separate.
    edit_url = f"{FILE_EDIT}?path=%2F&site=s1&lang=ru&full_src=Y&new=Y"
    r = session.get(edit_url, timeout=90, verify=False, allow_redirects=True)
    r.raise_for_status()

    soup = BeautifulSoup(r.text, "html.parser")
    form = soup.find("form", {"name": "ffilemanedit"}) or soup.find("form")
    if not form:
        raise RuntimeError(f"file edit form not found for {filename}")

    data: dict[str, str] = {}
    for inp in form.find_all("input"):
        name = inp.get("name")
        if name and name not in data:
            data[name] = inp.get("value", "")

    data["filesrc"] = content
    data["filename"] = filename
    data["path"] = "/"
    data["site"] = "s1"
    data["lang"] = "ru"
    data["save"] = "Y"

    action = form.get("action") or "/bitrix/admin/fileman_file_edit.php"
    post_url = urljoin(BITRIX_BASE, action)
    return session.post(post_url, data=data, timeout=180, verify=False, allow_redirects=True)


def main() -> int:
    args = parse_args()

    city_rows = load_city_rows(Path(args.city_map))
    main_urls = load_main_urls(Path(args.plan))
    city_urls = [x["new_url"] for x in city_rows]
    all_urls = sorted(set(main_urls + city_urls + [normalize_url(BITRIX_BASE)]))

    sitemap_xml = build_sitemap_xml(all_urls)
    robots_txt = f"User-agent: *\nDisallow:\n\nSitemap: {BITRIX_BASE}/sitemap.xml\n"

    result: dict[str, str] = {}

    with requests.Session() as s:
        s.headers.update({"User-Agent": "Mozilla/5.0"})
        login(s)

        # 1) Rename conflicting folders /sitemap.xml and /robots.txt if they exist.
        stamp = datetime.now().strftime("%Y%m%d%H%M%S")
        for item in ("sitemap.xml", "robots.txt"):
            probe = s.get(
                f"{BITRIX_BASE}/{item}/{item}",
                timeout=60,
                verify=False,
                allow_redirects=True,
            )
            result[f"{item}_nested_before_http"] = str(probe.status_code)
            if probe.status_code == 200:
                backup = f"_migr_backup_{item.replace('.', '_')}_{stamp}"
                rr = rename_item(s, "/", item, backup)
                result[f"{item}_rename_http"] = str(rr.status_code)
                result[f"{item}_rename_error"] = "1" if has_error(rr.text) else "0"
                result[f"{item}_backup_name"] = backup

        # 2) Remove old temporary aliases from root .htaccess.
        htaccess_content, htaccess_form = fetch_edit_src(s, "/.htaccess")
        htaccess_new = remove_htaccess_aliases(htaccess_content)
        htaccess_save = save_edit_src(s, "/.htaccess", htaccess_form, htaccess_new)
        result["htaccess_save_http"] = str(htaccess_save.status_code)
        result["htaccess_save_error"] = "1" if has_error(htaccess_save.text) else "0"

        # 3) Save real root files.
        save_sitemap = save_root_file(s, "sitemap.xml", sitemap_xml)
        save_robots = save_root_file(s, "robots.txt", robots_txt)
        result["sitemap_save_http"] = str(save_sitemap.status_code)
        result["sitemap_save_error"] = "1" if has_error(save_sitemap.text) else "0"
        result["robots_save_http"] = str(save_robots.status_code)
        result["robots_save_error"] = "1" if has_error(save_robots.text) else "0"

        # 4) Public verification.
        pub_sitemap = s.get(BITRIX_BASE + "/sitemap.xml", timeout=90, verify=False, allow_redirects=True)
        pub_robots = s.get(BITRIX_BASE + "/robots.txt", timeout=90, verify=False, allow_redirects=True)
        nested_sitemap = s.get(BITRIX_BASE + "/sitemap.xml/sitemap.xml", timeout=90, verify=False, allow_redirects=True)
        nested_robots = s.get(BITRIX_BASE + "/robots.txt/robots.txt", timeout=90, verify=False, allow_redirects=True)

        sitemap_ok = (
            pub_sitemap.status_code == 200
            and "<urlset" in pub_sitemap.text
            and "</urlset>" in pub_sitemap.text
        )
        robots_ok = (
            pub_robots.status_code == 200
            and f"Sitemap: {BITRIX_BASE}/sitemap.xml" in pub_robots.text
        )

        result["public_sitemap_http"] = str(pub_sitemap.status_code)
        result["public_sitemap_final_url"] = pub_sitemap.url
        result["public_sitemap_ok"] = "1" if sitemap_ok else "0"
        result["public_robots_http"] = str(pub_robots.status_code)
        result["public_robots_final_url"] = pub_robots.url
        result["public_robots_ok"] = "1" if robots_ok else "0"
        result["public_nested_sitemap_http"] = str(nested_sitemap.status_code)
        result["public_nested_robots_http"] = str(nested_robots.status_code)
        result["url_count"] = str(len(all_urls))
        result["city_count"] = str(len(city_urls))
        result["main_count"] = str(len(main_urls))

    report = Path(args.report)
    report.parent.mkdir(parents=True, exist_ok=True)
    lines = [f"date={date.today().isoformat()}"]
    lines.extend(f"{k}={v}" for k, v in result.items())
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"[done] report={report}")
    print(f"[done] public_sitemap_http={result['public_sitemap_http']} ok={result['public_sitemap_ok']}")
    print(f"[done] public_robots_http={result['public_robots_http']} ok={result['public_robots_ok']}")
    return 0 if (result["public_sitemap_ok"] == "1" and result["public_robots_ok"] == "1") else 1


if __name__ == "__main__":
    raise SystemExit(main())
