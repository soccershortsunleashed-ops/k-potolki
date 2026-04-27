# Donor Full Pass (2026-04-23)

Источник: `https://k-potolki.ru/`  
Цель: инвентаризация публичных URL и полная выгрузка изображений/видео с сохранением структуры.

## Запуск

```bash
python artifacts/migration/crawl_donor_full.py \
  --base-url https://k-potolki.ru \
  --out-dir artifacts/donor-full-pass-2026-04-23-v2 \
  --timeout 40 \
  --max-pages 1000
```

## Результат

- `seeds_total`: 264
- `pages_total`: 264
- `pages_ok`: 264
- `pages_error`: 0
- `assets_total`: 4110
- `assets_ok`: 4110
- `assets_error`: 0

## Артефакты

- `all_pages.csv`
- `all_links.csv`
- `all_assets.csv`
- `download_report.csv`
- `summary.json`
- `html/**`
- `assets/**`
