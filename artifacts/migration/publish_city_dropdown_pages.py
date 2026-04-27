#!/usr/bin/env python3
"""Publish city dropdown pages from donor to target via INTEC module route."""

from __future__ import annotations

import argparse
import csv
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

from publish_batch_from_plan import build_content_from_html
from publish_batch_via_intec_module import (
    BITRIX_BASE,
    build_direct_module_edit_url,
    login,
    save_content_by_edit_url,
)

DONOR_BASE = "https://k-potolki.ru"
DONOR_PAGE = DONOR_BASE + "/natyazhnye-potolki-tseny/kalkulyator"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Publish city dropdown pages")
    p.add_argument(
        "--report-dir",
        default=f"artifacts/migration-reports-{date.today().isoformat()}",
        help="Output reports dir",
    )
    p.add_argument("--limit", type=int, default=0, help="Optional limit")
    p.add_argument(
        "--keep-moscow",
        action="store_true",
        help="Also publish Moscow city URL as /goroda/moskva/...",
    )
    return p.parse_args()


def extract_city_links(session: requests.Session) -> list[dict[str, str]]:
    r = session.get(DONOR_PAGE, timeout=60)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")

    rows: dict[str, dict[str, str]] = {}
    for a in soup.select("a.city_item[href]"):
        href = a["href"].strip()
        name = " ".join(a.get_text(" ", strip=True).split())
        if not href.startswith("http"):
            continue
        host = urlparse(href).netloc.lower()
        if host == "k-potolki.ru":
            slug = "moskva"
        elif host.endswith(".k-potolki.ru"):
            slug = host[: -len(".k-potolki.ru")]
        else:
            continue

        rows[href] = {
            "city_name": name or slug,
            "city_slug": slug,
            "old_url": href.rstrip("/"),
        }

    out = sorted(rows.values(), key=lambda x: x["city_slug"])
    return out


def to_target_url(city_slug: str, old_url: str) -> tuple[str, str]:
    parsed = urlparse(old_url)
    suffix_path = parsed.path.strip("/")
    if suffix_path:
        target_path = f"/goroda/{city_slug}/{suffix_path}/index.php"
        new_url = f"{BITRIX_BASE}/goroda/{city_slug}/{suffix_path}"
    else:
        target_path = f"/goroda/{city_slug}/index.php"
        new_url = f"{BITRIX_BASE}/goroda/{city_slug}"
    return target_path, new_url


def rewrite_city_dropdown_links(content: str) -> str:
    soup = BeautifulSoup(content, "html.parser")
    for a in soup.select("a.city_item[href]"):
        href = a.get("href", "").strip()
        if not href.startswith("http"):
            continue
        parsed = urlparse(href)
        host = parsed.netloc.lower()
        if host == "k-potolki.ru":
            slug = "moskva"
        elif host.endswith(".k-potolki.ru"):
            slug = host[: -len(".k-potolki.ru")]
        else:
            continue

        path = parsed.path.strip("/")
        query = f"?{parsed.query}" if parsed.query else ""
        if slug == "moskva":
            mapped = f"{BITRIX_BASE}/{path}{query}" if path else f"{BITRIX_BASE}/{query}".rstrip("?")
        else:
            mapped = (
                f"{BITRIX_BASE}/goroda/{slug}/{path}{query}"
                if path
                else f"{BITRIX_BASE}/goroda/{slug}{query}"
            )
        a["href"] = mapped
    return str(soup)


def is_save_error(resp: requests.Response) -> bool:
    txt = resp.text
    # Bitrix often has cp1251 mojibake in script output; catch both normal and mojibake.
    return ("Ошибка" in txt) or ("РћС€РёР±РєР" in txt)


def main() -> int:
    args = parse_args()
    out_dir = Path(args.report_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"upload-report-city-dropdown-{date.today().isoformat()}.csv"

    with requests.Session() as donor_s:
        donor_s.headers.update({"User-Agent": "Mozilla/5.0"})
        cities = extract_city_links(donor_s)

    if not args.keep_moscow:
        cities = [x for x in cities if x["city_slug"] != "moskva"]
    if args.limit > 0:
        cities = cities[: args.limit]

    if not cities:
        print("[warn] no city links found")
        return 1

    report: list[dict[str, str]] = []
    with requests.Session() as donor_s, requests.Session() as target_s:
        donor_s.headers.update({"User-Agent": "Mozilla/5.0"})
        target_s.headers.update({"User-Agent": "Mozilla/5.0"})
        login(target_s)

        total = len(cities)
        for i, row in enumerate(cities, start=1):
            city = row["city_name"]
            slug = row["city_slug"]
            old_url = row["old_url"]
            target_path, new_url = to_target_url(slug, old_url)

            status = "fail"
            upload_http = ""
            verify_http = ""
            edit_url = ""
            error = ""

            try:
                r = donor_s.get(old_url, timeout=60)
                r.raise_for_status()

                content, _title = build_content_from_html(r.text, old_url)
                content = rewrite_city_dropdown_links(content)
                edit_url = build_direct_module_edit_url(target_path, new_url)
                save = save_content_by_edit_url(target_s, edit_url, content)
                upload_http = str(save.status_code)

                if save.status_code == 200 and not is_save_error(save):
                    verify = target_s.get(new_url, timeout=60, verify=False, allow_redirects=True)
                    verify_http = str(verify.status_code)
                    status = "ok" if verify_http.startswith("2") else "warn"
                else:
                    error = "save response contains error"
            except Exception as exc:
                error = str(exc)

            report.append(
                {
                    "city_name": city,
                    "city_slug": slug,
                    "old_url": old_url,
                    "new_url": new_url,
                    "target_path": target_path,
                    "status": status,
                    "upload_http": upload_http,
                    "verify_http": verify_http,
                    "edit_url": edit_url,
                    "error": error,
                }
            )
            print(f"[{i}/{total}] {slug} -> {status}")

    with out_file.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "city_name",
                "city_slug",
                "old_url",
                "new_url",
                "target_path",
                "status",
                "upload_http",
                "verify_http",
                "edit_url",
                "error",
            ],
        )
        w.writeheader()
        w.writerows(report)

    ok = sum(1 for x in report if x["status"] == "ok")
    warn = sum(1 for x in report if x["status"] == "warn")
    fail = sum(1 for x in report if x["status"] == "fail")
    print(f"[done] report: {out_file}")
    print(f"[done] ok={ok} warn={warn} fail={fail}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
