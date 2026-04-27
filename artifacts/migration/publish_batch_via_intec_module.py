#!/usr/bin/env python3
"""Publish batch through INTEC module route (?bitrix_include_areas=Y)."""

from __future__ import annotations

import argparse
import csv
import html as htmllib
import re
from datetime import date
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urljoin, urlparse

import requests
from bs4 import BeautifulSoup

from publish_batch_from_plan import build_content_from_html

BITRIX_BASE = "https://k-potolki.intecwork1.ru"
BITRIX_LOGIN = BITRIX_BASE + "/bitrix/admin/index.php?lang=ru"
BITRIX_ADMIN = BITRIX_BASE + "/bitrix/admin/"
BITRIX_EDIT = BITRIX_BASE + "/bitrix/admin/public_file_edit.php"
BITRIX_USERNAME = "admin"
BITRIX_PASSWORD = "dTcyf05ghbikf"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Publish batch via INTEC module route")
    p.add_argument("--plan", required=True, help="Path to batch_plan.csv")
    p.add_argument("--batch-id", required=True, help="Batch id")
    p.add_argument(
        "--report-dir",
        default=f"artifacts/migration-reports-{date.today().isoformat()}",
        help="Output reports dir",
    )
    p.add_argument("--limit", type=int, default=0, help="Optional limit")
    return p.parse_args()


def load_batch(plan_path: Path, batch_id: str, limit: int) -> list[dict]:
    rows: list[dict] = []
    with plan_path.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            if row.get("publish_batch_id") != batch_id:
                continue
            if row.get("migration_status", "").lower() != "todo":
                continue
            rows.append(row)
    if limit > 0:
        rows = rows[:limit]
    return rows


def login(session: requests.Session) -> None:
    r = session.get(BITRIX_LOGIN, timeout=40, verify=False)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    sessid = (soup.find("input", {"name": "sessid"}) or {}).get("value", "")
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
    session.post(BITRIX_LOGIN, data=data, timeout=40, verify=False, allow_redirects=True)
    chk = session.get(BITRIX_ADMIN, timeout=40, verify=False)
    if "AUTH_FORM" in chk.text and "USER_LOGIN" in chk.text:
        raise RuntimeError("Bitrix auth failed")


def extract_module_edit_url(session: requests.Session, new_url: str) -> str:
    page = session.get(new_url.rstrip("/") + "/?bitrix_include_areas=Y", timeout=60, verify=False)
    page.raise_for_status()
    m = re.search(r"/bitrix/admin/public_file_edit\.php\?lang=ru[^\"']+", page.text, re.IGNORECASE)
    if not m:
        raise RuntimeError("module edit link not found")
    return urljoin(BITRIX_BASE, htmllib.unescape(m.group(0)).replace("\\", ""))


def build_direct_module_edit_url(target_path: str, new_url: str) -> str:
    path = target_path or (urlparse(new_url).path.rstrip("/") + "/index.php")
    back_path = path.rsplit("/index.php", 1)[0] + "/"
    query = urlencode(
        {
            "lang": "ru",
            "path": path,
            "site": "s1",
            "back_url": f"{back_path}?bitrix_include_areas=Y",
            "templateID": "universelite_s1",
            "siteTemplateId": "universelite_s1",
        }
    )
    return f"{BITRIX_EDIT}?{query}"


def save_content_by_edit_url(session: requests.Session, edit_url: str, content: str) -> requests.Response:
    e = session.get(edit_url, timeout=60, verify=False)
    e.raise_for_status()
    soup = BeautifulSoup(e.text, "html.parser")
    form: dict[str, str] = {}
    for inp in soup.find_all("input", type="hidden"):
        name = inp.get("name")
        if name:
            form[name] = inp.get("value", "")

    q = parse_qs(urlparse(edit_url).query)
    if not form:
        for k, v in q.items():
            if v:
                form[k] = v[0]

    form["filesrc_pub"] = content
    form["save"] = "Y"
    form.setdefault("lang", "ru")
    form.setdefault("site", "s1")
    form.setdefault("mode", "public")
    if "templateID" in q:
        form["templateID"] = q["templateID"][0]
    if "siteTemplateId" in q:
        form["siteTemplateId"] = q["siteTemplateId"][0]
    if "path" in q:
        form["path"] = q["path"][0]

    return session.post(
        BITRIX_EDIT,
        params={"lang": "ru", "site": "s1", "path": form.get("path", "")},
        data=form,
        timeout=180,
        verify=False,
    )


def main() -> int:
    args = parse_args()
    plan_path = Path(args.plan)
    rows = load_batch(plan_path, args.batch_id, args.limit)
    if not rows:
        print(f"[warn] no rows to process for {args.batch_id}")
        return 1

    out_dir = Path(args.report_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"upload-report-{args.batch_id}-module.csv"

    report: list[dict[str, str]] = []
    with requests.Session() as s:
        s.headers.update({"User-Agent": "Mozilla/5.0"})
        login(s)

        for i, row in enumerate(rows, start=1):
            old_url = row["old_url"]
            new_url = row["new_url"]
            src = Path(row["source_html_file"])
            status = "fail"
            mode = "module_include_areas"
            upload_http = ""
            verify_http = ""
            error = ""
            edit_url = ""

            try:
                if not src.exists():
                    raise FileNotFoundError(str(src))
                donor_html = src.read_text(encoding="utf-8", errors="ignore")
                content, _title = build_content_from_html(donor_html, old_url)

                try:
                    edit_url = extract_module_edit_url(s, new_url)
                except Exception:
                    edit_url = build_direct_module_edit_url(row.get("target_path", ""), new_url)
                    mode = "module_direct_path"
                save_resp = save_content_by_edit_url(s, edit_url, content)
                upload_http = str(save_resp.status_code)

                if save_resp.status_code == 200 and "Ошибка" not in save_resp.text:
                    verify = s.get(new_url, timeout=60, verify=False, allow_redirects=True)
                    verify_http = str(verify.status_code)
                    status = "ok" if verify_http.startswith("2") else "warn"
                else:
                    error = "save response contains error"
            except Exception as exc:
                error = str(exc)

            report.append(
                {
                    "batch_id": args.batch_id,
                    "old_url": old_url,
                    "new_url": new_url,
                    "status": status,
                    "mode": mode,
                    "upload_http": upload_http,
                    "verify_http": verify_http,
                    "edit_url": edit_url,
                    "error": error,
                }
            )
            print(f"[{i}/{len(rows)}] {new_url} -> {status}")

    with out_file.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "batch_id",
                "old_url",
                "new_url",
                "status",
                "mode",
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
