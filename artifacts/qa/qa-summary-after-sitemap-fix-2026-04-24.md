# QA Report After sitemap/robots Fix (2026-04-24)

## Scope
- Re-ran full target audit from `batch_plan.csv` (198 migrated pages).
- Verified `sitemap.xml` and `robots.txt` availability.

## Results
- Pages checked: **198**
- Pages OK: **198**
- Page failures: **0**
- Internal links/assets checked: **1045**
- Internal links/assets OK: **374**
- Internal links/assets failed: **671** (all `404`)

## Key Notes
- `https://k-potolki.intecwork1.ru/sitemap.xml` -> `200`
- `https://k-potolki.intecwork1.ru/robots.txt` -> `200`
- Legacy nested paths are gone:
  - `/sitemap.xml/sitemap.xml` -> `404`
  - `/robots.txt/robots.txt` -> `404`

## 404 Breakdown (top prefixes)
- `/upload/*` -> **502**
- `/sites/*` -> **165**
- `/wp-content/*` -> **2**
- `/favicon.png` -> **1**
- `/policy` -> **1**

## Interpretation
- Page-level migration is stable (all pages open).
- Remaining failures are mainly **missing media/static assets** from donor markup (Drupal paths `/sites/...`, plus `/upload/...`), not broken page URLs from the migration plan.

## Output Files
- `artifacts/qa/target-pages-health-2026-04-24.csv`
- `artifacts/qa/target-internal-links-health-2026-04-24.csv`
- `artifacts/qa/target-broken-links-2026-04-24.csv`
- `artifacts/qa/target-page-link-map-2026-04-24.csv`
- `artifacts/qa/sitemap-robots-fix-2026-04-24.txt`
