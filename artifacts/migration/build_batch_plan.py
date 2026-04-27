#!/usr/bin/env python3
"""Build execution batch plan and template mapping from migration registry."""

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Dict, List, Tuple
from urllib.parse import urlparse


@dataclass
class Row:
    old_url: str
    new_url: str
    target_path: str
    host: str
    section: str
    page_type: str
    priority: str
    migration_status: str
    daily_batch: str
    template: str
    design_source: str
    assignee: str
    notes: str
    source_html_exists: str
    source_html_file: str
    publish_batch_id: str


PRIORITY_ORDER = {"P1": 1, "P2": 2, "P3": 3}
SECTION_ORDER = {
    "home": 1,
    "kontakty": 2,
    "po-oformleniyu": 3,
    "gotovye-resheniya": 4,
    "natyazhnye-potolki-tseny": 5,
    "po-materialu": 6,
    "pvkh-potolki": 7,
    "proizvoditeli": 8,
    "katalog": 9,
    "o-kompanii": 10,
    "stati": 11,
    "product-category": 12,
}
DEFAULT_TEMPLATE_BY_SECTION = {
    "home": "tpl-home-v1",
    "kontakty": "tpl-contacts-v1",
    "po-oformleniyu": "tpl-service-category-v1",
    "gotovye-resheniya": "tpl-room-solution-v1",
    "natyazhnye-potolki-tseny": "tpl-pricing-v1",
    "po-materialu": "tpl-service-category-v1",
    "pvkh-potolki": "tpl-service-category-v1",
    "proizvoditeli": "tpl-manufacturer-v1",
    "katalog": "tpl-portfolio-list-v1",
    "o-kompanii": "tpl-content-page-v1",
    "stati": "tpl-article-v1",
    "product-category": "tpl-content-page-v1",
    "privacy-policy": "tpl-content-page-v1",
    "sertifikaty-kachestva": "tpl-content-page-v1",
}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Build migration batch plan")
    p.add_argument(
        "--registry",
        default="artifacts/url-migration-registry.csv",
        help="Source migration registry",
    )
    p.add_argument(
        "--source-pass-dir",
        default="artifacts/donor-full-pass-2026-04-23-v2",
        help="Dir with html snapshots",
    )
    p.add_argument(
        "--out-dir",
        default=f"artifacts/migration-plan-{date.today().isoformat()}",
        help="Output directory for plan files",
    )
    p.add_argument("--batch-size", type=int, default=10, help="Pages per publish batch")
    p.add_argument("--batch-prefix", default="C1", help="Batch prefix")
    p.add_argument(
        "--include-subdomains",
        action="store_true",
        help="Include non-root subdomains in todo plan",
    )
    return p.parse_args()


def strip_quotes(s: str) -> str:
    t = (s or "").strip()
    if t.startswith('"') and t.endswith('"') and len(t) >= 2:
        return t[1:-1]
    return t


def donor_url_to_local_html(source_pass_dir: Path, donor_url: str) -> Path:
    parsed = urlparse(donor_url)
    rel = parsed.path.strip("/")
    if not rel:
        return source_pass_dir / "html" / "index.html"
    return source_pass_dir / "html" / rel / "index.html"


def target_path_from_new_url(new_url: str) -> str:
    parsed = urlparse(new_url)
    p = parsed.path or "/"
    if p.endswith("/"):
        return p + "index.php" if p != "/" else "/index.php"
    if p.endswith(".php"):
        return p
    return p + "/index.php"


def load_rows(registry_path: Path, source_pass_dir: Path, include_subdomains: bool) -> List[Row]:
    raw = list(csv.DictReader(registry_path.open(encoding="utf-8-sig", newline="")))
    rows: List[Row] = []
    seen = set()

    for rr in raw:
        old_key = None
        for k in rr.keys():
            if "old_url" in (k or ""):
                old_key = k
                break
        old_url = strip_quotes(rr.get(old_key or "old_url", ""))
        if not old_url:
            continue
        if old_url in seen:
            continue
        seen.add(old_url)

        parsed_old = urlparse(old_url)
        host = parsed_old.netloc.lower()
        if not include_subdomains and host != "k-potolki.ru":
            continue

        new_url = strip_quotes(rr.get("new_url", "")) or f"https://k-potolki.intecwork1.ru{parsed_old.path}"
        section = strip_quotes(rr.get("section", "")) or (parsed_old.path.strip("/").split("/")[0] if parsed_old.path.strip("/") else "home")
        page_type = strip_quotes(rr.get("page_type", "")) or "content-page"
        priority = strip_quotes(rr.get("priority", "")) or "P3"
        status = strip_quotes(rr.get("migration_status", "")) or "todo"
        daily_batch = strip_quotes(rr.get("daily_batch", ""))
        template = strip_quotes(rr.get("template", "")) or DEFAULT_TEMPLATE_BY_SECTION.get(section, "tpl-content-page-v1")
        design_source = strip_quotes(rr.get("design_source", "")) or "Unified Intec style"
        assignee = strip_quotes(rr.get("assignee", ""))
        notes = strip_quotes(rr.get("notes", ""))
        target_path = target_path_from_new_url(new_url)
        html_file = donor_url_to_local_html(source_pass_dir, old_url)

        rows.append(
            Row(
                old_url=old_url,
                new_url=new_url,
                target_path=target_path,
                host=host,
                section=section,
                page_type=page_type,
                priority=priority,
                migration_status=status,
                daily_batch=daily_batch,
                template=template,
                design_source=design_source,
                assignee=assignee,
                notes=notes,
                source_html_exists="yes" if html_file.exists() else "no",
                source_html_file=str(html_file).replace("\\", "/"),
                publish_batch_id="",
            )
        )
    return rows


def assign_batches(rows: List[Row], batch_size: int, batch_prefix: str) -> None:
    todo = [r for r in rows if r.migration_status.lower() == "todo"]

    def sort_key(r: Row) -> Tuple[int, int, str]:
        return (
            PRIORITY_ORDER.get(r.priority, 99),
            SECTION_ORDER.get(r.section, 99),
            r.old_url,
        )

    todo_sorted = sorted(todo, key=sort_key)
    batch_num = 1
    for i, r in enumerate(todo_sorted):
        if i and i % batch_size == 0:
            batch_num += 1
        r.publish_batch_id = f"{date.today().isoformat()}-{batch_prefix}-B{batch_num:02d}"


def write_csv(path: Path, rows: List[Row]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "old_url",
        "new_url",
        "target_path",
        "host",
        "section",
        "page_type",
        "priority",
        "migration_status",
        "daily_batch",
        "publish_batch_id",
        "template",
        "design_source",
        "assignee",
        "source_html_exists",
        "source_html_file",
        "notes",
    ]
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: getattr(r, k) for k in fields})


def write_template_matrix(path: Path, rows: List[Row]) -> None:
    agg: Dict[Tuple[str, str, str], int] = defaultdict(int)
    for r in rows:
        agg[(r.section, r.page_type, r.template)] += 1
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["section", "page_type", "template", "count"])
        for (section, page_type, template), count in sorted(agg.items()):
            w.writerow([section, page_type, template, count])


def write_batch_files(out_dir: Path, rows: List[Row]) -> None:
    per_batch: Dict[str, List[Row]] = defaultdict(list)
    for r in rows:
        if r.publish_batch_id:
            per_batch[r.publish_batch_id].append(r)

    batches_dir = out_dir / "batches"
    batches_dir.mkdir(parents=True, exist_ok=True)

    for batch_id, items in sorted(per_batch.items()):
        csv_path = batches_dir / f"{batch_id}.csv"
        txt_path = batches_dir / f"{batch_id}.links.txt"
        with csv_path.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["old_url", "new_url", "target_path", "section", "priority", "template", "source_html_exists"])
            for r in items:
                w.writerow([r.old_url, r.new_url, r.target_path, r.section, r.priority, r.template, r.source_html_exists])
        with txt_path.open("w", encoding="utf-8") as f:
            for r in items:
                f.write(r.new_url.rstrip("/") + "\n")


def write_summary(path: Path, rows: List[Row]) -> None:
    todo = [r for r in rows if r.migration_status.lower() == "todo"]
    done = [r for r in rows if r.migration_status.lower() == "review"]
    by_status = Counter(r.migration_status for r in rows)
    by_priority = Counter(r.priority for r in rows)
    by_section = Counter(r.section for r in rows)
    by_batch = Counter(r.publish_batch_id for r in todo if r.publish_batch_id)

    lines = [
        f"total_rows={len(rows)}",
        f"todo={len(todo)}",
        f"review={len(done)}",
        "",
        "status_counts:",
    ]
    for k, v in sorted(by_status.items()):
        lines.append(f"  {k}: {v}")
    lines.append("priority_counts:")
    for k, v in sorted(by_priority.items()):
        lines.append(f"  {k}: {v}")
    lines.append("top_sections:")
    for k, v in by_section.most_common(15):
        lines.append(f"  {k}: {v}")
    lines.append("batch_counts:")
    for k, v in sorted(by_batch.items()):
        lines.append(f"  {k}: {v}")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    args = parse_args()
    registry_path = Path(args.registry)
    source_pass_dir = Path(args.source_pass_dir)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = load_rows(registry_path, source_pass_dir, include_subdomains=args.include_subdomains)
    assign_batches(rows, batch_size=args.batch_size, batch_prefix=args.batch_prefix)

    write_csv(out_dir / "batch_plan.csv", rows)
    write_template_matrix(out_dir / "template_matrix.csv", rows)
    write_batch_files(out_dir, rows)
    write_summary(out_dir / "summary.txt", rows)

    print(f"[ok] rows: {len(rows)}")
    print(f"[ok] todo: {sum(1 for r in rows if r.migration_status.lower() == 'todo')}")
    print(f"[ok] review: {sum(1 for r in rows if r.migration_status.lower() == 'review')}")
    print(f"[ok] out: {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

