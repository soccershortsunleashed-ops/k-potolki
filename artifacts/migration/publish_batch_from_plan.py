#!/usr/bin/env python3
"""Publish one batch from batch plan into Bitrix public_file_edit."""

from __future__ import annotations

import argparse
import csv
import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Dict, Iterable, List, Optional
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

BITRIX_BASE = "https://k-potolki.intecwork1.ru"
BITRIX_ADMIN = BITRIX_BASE + "/bitrix/admin"
BITRIX_LOGIN = BITRIX_ADMIN + "/index.php?lang=ru"
BITRIX_EDIT = BITRIX_ADMIN + "/public_file_edit.php"
BITRIX_USERNAME = "admin"
BITRIX_PASSWORD = "dTcyf05ghbikf"
SOURCE_BASE = "https://k-potolki.ru"


STYLE = """<style>
.mi-wrap{max-width:1240px;margin:20px auto;padding:0 16px;font-family:Arial,sans-serif;color:#1f2937}
.mi-meta{font-size:12px;color:#6b7280;margin-bottom:12px}
.mi-content{line-height:1.6;font-size:18px}
.mi-content img{max-width:100%;height:auto}
.mi-content video{max-width:100%;height:auto;display:block}
.mi-content table{max-width:100%;display:block;overflow:auto}
.mi-content a{color:#1458b8}
@media (max-width: 900px){.mi-content{font-size:16px}}
</style>"""


@dataclass
class PlanRow:
    old_url: str
    new_url: str
    target_path: str
    section: str
    priority: str
    migration_status: str
    publish_batch_id: str
    template: str
    source_html_exists: str
    source_html_file: str


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Publish batch from migration plan")
    p.add_argument("--plan", required=True, help="Path to batch_plan.csv")
    p.add_argument("--batch-id", required=True, help="Batch id, e.g. 2026-04-24-C1-B01")
    p.add_argument(
        "--report-dir",
        default=f"artifacts/migration-reports-{date.today().isoformat()}",
        help="Directory for upload report",
    )
    p.add_argument("--limit", type=int, default=0, help="Optional page limit for partial test")
    return p.parse_args()


def load_batch_rows(plan_path: Path, batch_id: str, limit: int) -> List[PlanRow]:
    out: List[PlanRow] = []
    with plan_path.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            if row.get("publish_batch_id", "") != batch_id:
                continue
            if row.get("migration_status", "").lower() != "todo":
                continue
            out.append(
                PlanRow(
                    old_url=row.get("old_url", ""),
                    new_url=row.get("new_url", ""),
                    target_path=row.get("target_path", ""),
                    section=row.get("section", ""),
                    priority=row.get("priority", ""),
                    migration_status=row.get("migration_status", ""),
                    publish_batch_id=row.get("publish_batch_id", ""),
                    template=row.get("template", ""),
                    source_html_exists=row.get("source_html_exists", "no"),
                    source_html_file=row.get("source_html_file", ""),
                )
            )
    if limit > 0:
        return out[:limit]
    return out


def to_abs(url: str) -> str:
    if not url:
        return ""
    u = url.strip()
    if u.startswith(("http://", "https://", "data:", "tel:", "mailto:", "#")):
        return u
    return urljoin(SOURCE_BASE + "/", u)


def rewrite_srcset(value: str) -> str:
    if not value:
        return value
    parts: List[str] = []
    for item in value.split(","):
        chunk = item.strip()
        if not chunk:
            continue
        bits = chunk.split()
        if not bits:
            continue
        bits[0] = to_abs(bits[0])
        parts.append(" ".join(bits))
    return ", ".join(parts)


def normalize_media_and_links(scope: BeautifulSoup) -> None:
    for node in scope.select("*"):
        for attr in ["src", "href", "poster", "data-src", "data-original", "data-lazy-src", "data-src-big"]:
            if node.has_attr(attr):
                node[attr] = to_abs(node.get(attr, ""))
        if node.has_attr("srcset"):
            node["srcset"] = rewrite_srcset(node.get("srcset", ""))
        if node.has_attr("data-srcset"):
            node["data-srcset"] = rewrite_srcset(node.get("data-srcset", ""))
        if node.has_attr("style"):
            style = node.get("style", "")

            def repl(m):
                raw = m.group(1).strip().strip("'").strip('"')
                return "url('" + to_abs(raw) + "')"

            node["style"] = re.sub(r"url\(([^)]+)\)", repl, style, flags=re.IGNORECASE)


def choose_main_node(soup: BeautifulSoup):
    candidates = [
        "#block-system-main",
        "#catalog-item-page",
        "article.node",
        ".region-content",
        "main[role='main']",
        "main",
        "article",
    ]
    best = None
    best_len = 0
    for sel in candidates:
        n = soup.select_one(sel)
        if not n:
            continue
        text_len = len(n.get_text(" ", strip=True))
        if text_len > best_len:
            best = n
            best_len = text_len
    if best is not None:
        return best
    return soup.body or soup


def build_content_from_html(html: str, donor_url: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    node = choose_main_node(soup)
    node_clone = BeautifulSoup(str(node), "html.parser")

    for bad in node_clone.select("script,style,noscript,link[rel='stylesheet']"):
        bad.decompose()
    normalize_media_and_links(node_clone)

    h1 = node_clone.select_one("h1")
    title = h1.get_text(" ", strip=True) if h1 else (soup.title.get_text(" ", strip=True) if soup.title else donor_url)

    body_html = str(node_clone)
    return (
        STYLE
        + "\n<div class='mi-wrap'>"
        + f"\n  <div class='mi-meta'>Источник: <a href='{donor_url}' target='_blank' rel='noopener'>{donor_url}</a></div>"
        + "\n  <div class='mi-content'>"
        + body_html
        + "\n  </div>"
        + "\n</div>\n"
    ), title


def login_and_get_sessid(session: requests.Session) -> str:
    r = session.get(BITRIX_LOGIN, timeout=60)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    sessid_input = soup.find("input", {"name": "sessid"})
    sessid = sessid_input.get("value", "") if sessid_input else ""

    data = {
        "AUTH_FORM": "Y",
        "TYPE": "AUTH",
        "USER_LOGIN": BITRIX_USERNAME,
        "USER_PASSWORD": BITRIX_PASSWORD,
        "USER_REMEMBER": "Y",
        "Login": "Войти",
        "lang": "ru",
        "sessid": sessid,
    }
    r2 = session.post(BITRIX_LOGIN, data=data, timeout=60, allow_redirects=True)
    r2.raise_for_status()
    r3 = session.get(BITRIX_ADMIN + "/", timeout=60)
    if "AUTH_FORM" in r3.text and "USER_LOGIN" in r3.text:
        raise RuntimeError("Bitrix auth failed")
    # sessid for file edit form
    return sessid


def extract_edit_form_defaults(session: requests.Session, target_path: str) -> Dict[str, str]:
    r = session.get(BITRIX_EDIT, params={"lang": "ru", "site": "s1", "path": target_path}, timeout=120)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    defaults: Dict[str, str] = {}
    for inp in soup.find_all("input", type="hidden"):
        name = inp.get("name")
        if name:
            defaults[name] = inp.get("value", "")
    return defaults


def upload_page(session: requests.Session, target_path: str, content_html: str) -> requests.Response:
    defaults = extract_edit_form_defaults(session, target_path)
    data = {
        "lang": "ru",
        "site": "s1",
        "path": target_path,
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
        "filesrc_pub": content_html,
    }
    # Keep fields Bitrix requires from existing form.
    data.update(defaults)
    resp = session.post(BITRIX_EDIT, params={"lang": "ru", "site": "s1", "path": target_path}, data=data, timeout=180)
    return resp


def verify_live(session: requests.Session, new_url: str) -> int:
    r = session.get(new_url, timeout=60, allow_redirects=True)
    return r.status_code


def main() -> int:
    args = parse_args()
    plan_path = Path(args.plan)
    rows = load_batch_rows(plan_path, args.batch_id, args.limit)
    if not rows:
        print(f"[warn] no todo rows for batch {args.batch_id}")
        return 1

    report_dir = Path(args.report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = report_dir / f"upload-report-{args.batch_id}.csv"

    out_rows: List[Dict[str, str]] = []
    with requests.Session() as s:
        s.headers.update({"User-Agent": "Mozilla/5.0"})
        login_and_get_sessid(s)

        for i, row in enumerate(rows, start=1):
            status = "fail"
            error = ""
            http_code = ""
            verify_code = ""
            content_size = "0"

            try:
                src = Path(row.source_html_file)
                if not src.exists():
                    raise FileNotFoundError(f"source html not found: {src}")
                html = src.read_text(encoding="utf-8", errors="ignore")
                content_html, _title = build_content_from_html(html, row.old_url)
                content_size = str(len(content_html))

                resp = upload_page(s, row.target_path, content_html)
                http_code = str(resp.status_code)

                if resp.status_code == 200 and "Ошибка" not in resp.text:
                    verify_code = str(verify_live(s, row.new_url))
                    status = "ok" if verify_code.startswith("2") else "warn"
                else:
                    error = "upload_response_not_ok"
            except Exception as e:
                error = str(e)

            out_rows.append(
                {
                    "batch_id": row.publish_batch_id,
                    "old_url": row.old_url,
                    "new_url": row.new_url,
                    "target_path": row.target_path,
                    "section": row.section,
                    "priority": row.priority,
                    "template": row.template,
                    "status": status,
                    "upload_http": http_code,
                    "verify_http": verify_code,
                    "content_size": content_size,
                    "error": error,
                }
            )
            print(f"[{i}/{len(rows)}] {row.new_url} -> {status}")

    fields = [
        "batch_id",
        "old_url",
        "new_url",
        "target_path",
        "section",
        "priority",
        "template",
        "status",
        "upload_http",
        "verify_http",
        "content_size",
        "error",
    ]
    with report_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out_rows)

    ok_count = sum(1 for r in out_rows if r["status"] == "ok")
    warn_count = sum(1 for r in out_rows if r["status"] == "warn")
    fail_count = sum(1 for r in out_rows if r["status"] == "fail")
    print(f"[done] report: {report_path}")
    print(f"[done] ok={ok_count} warn={warn_count} fail={fail_count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

