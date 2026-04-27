"""
МИГРАЦИЯ ПАЧКИ #1 - 15 СТРАНИЦ
P1 приоритет
"""

import sys
from pathlib import Path
import time

sys.path.insert(0, str(Path(__file__).parent))

from drupal_to_bitrix_migrator import (
    DonorScraper, BitrixUploader, PageMigrator,
    DOWNLOAD_DIR, OUTPUT_DIR, MEDIA_DIR,
    BITRIX_BASE, BITRIX_USERNAME, BITRIX_PASSWORD,
    DONOR_BASE
)

# Первая пачка - 15 страниц P1
BATCH_1 = [
    # /po-oformleniyu/ (10 страниц)
    {'donor': "https://k-potolki.ru/po-oformleniyu/natyazhnoj-potolok-s-shumoizolyatsiej", 'bitrix': "/po-oformleniyu/natyazhnoj-potolok-s-shumoizolyatsiej/index.php"},
    {'donor': "https://k-potolki.ru/po-oformleniyu/natyazhnoj-potolok-zvjozdnoe-nebo", 'bitrix': "/po-oformleniyu/natyazhnoj-potolok-zvjozdnoe-nebo/index.php"},
    {'donor': "https://k-potolki.ru/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu", 'bitrix': "/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php"},
    {'donor': "https://k-potolki.ru/po-oformleniyu/natyazhnye-potolki-so-svetovymi-liniyami", 'bitrix': "/po-oformleniyu/natyazhnye-potolki-so-svetovymi-liniyami/index.php"},
    {'donor': "https://k-potolki.ru/po-oformleniyu/paryaschie-natyazhnye-potolki", 'bitrix': "/po-oformleniyu/paryaschie-natyazhnye-potolki/index.php"},
    {'donor': "https://k-potolki.ru/po-oformleniyu/poluprozrachnye-natyazhnye-potolki", 'bitrix': "/po-oformleniyu/poluprozrachnye-natyazhnye-potolki/index.php"},
    {'donor': "https://k-potolki.ru/po-oformleniyu/slot-linii", 'bitrix': "/po-oformleniyu/slot-linii/index.php"},
    {'donor': "https://k-potolki.ru/po-oformleniyu/tenevye-natyazhnye-potolki", 'bitrix': "/po-oformleniyu/tenevye-natyazhnye-potolki/index.php"},
    {'donor': "https://k-potolki.ru/po-oformleniyu/trekovaya-sistema", 'bitrix': "/po-oformleniyu/trekovaya-sistema/index.php"},
    {'donor': "https://k-potolki.ru/po-oformleniyu/tsvetnye-potolki", 'bitrix': "/po-oformleniyu/tsvetnye-potolki/index.php"},
    
    # /katalog/ (5 страниц)
    {'donor': "https://k-potolki.ru/katalog/foto", 'bitrix': "/katalog/foto/index.php"},
    {'donor': "https://k-potolki.ru/katalog/idei-natyazhnogo-potolka", 'bitrix': "/katalog/idei-natyazhnogo-potolka/index.php"},
    {'donor': "https://k-potolki.ru/katalog/nashi-raboty", 'bitrix': "/katalog/nashi-raboty/index.php"},
    {'donor': "https://k-potolki.ru/katalog/natyazhnye-potolki-video", 'bitrix': "/katalog/natyazhnye-potolki-video/index.php"},
    {'donor': "https://k-potolki.ru/katalog/sliv-vody", 'bitrix': "/katalog/sliv-vody/index.php"},
]

print("="*60)
print("МИГРАЦИЯ ПАЧКИ #1 - 15 СТРАНИЦ")
print("="*60)
print(f"\nСтраниц: {len(BATCH_1)}")
print(f"Приоритет: P1 (высокий)")

# Директории
DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
MEDIA_DIR.mkdir(parents=True, exist_ok=True)

# Инициализация
print("\n[INIT] Инициализация...")
scraper = DonorScraper(DONOR_BASE, DOWNLOAD_DIR, MEDIA_DIR)
uploader = BitrixUploader(BITRIX_BASE, BITRIX_USERNAME, BITRIX_PASSWORD)

# Авторизация
print("\n[AUTH] Авторизация в Битрикс...")
if not uploader.login():
    print("[ERROR] Авторизация не удалась")
    sys.exit(1)
print("[OK] Авторизация успешна")

# Мигратор
migrator = PageMigrator(scraper, uploader, OUTPUT_DIR, MEDIA_DIR, {}) # Added output_dir, media_dir, proxy_config

# Миграция
results = []
start_time = time.time()

for i, page in enumerate(BATCH_1, 1):
    print(f"\n{'#'*60}")
    print(f"# СТРАНИЦА {i}/{len(BATCH_1)}")
    print(f"{'#'*60}")
    
    try:
        success = migrator.migrate(
            donor_url=page['donor'],
            bitrix_path=page['bitrix'],
            download_media=True,
            upload_media_to_bitrix=True,
            preserve_forms=True,
            extract_seo=True
        )
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
        success = False
    
    results.append({
        'url': page['donor'],
        'bitrix_path': page['bitrix'],
        'success': success
    })
    
    # Пауза между страницами
    if i < len(BATCH_1):
        print(f"\n[PAUSE] 5 секунд...")
        time.sleep(5)

# Время выполнения
elapsed = time.time() - start_time
hours, remainder = divmod(elapsed, 3600)
minutes, seconds = divmod(remainder, 60)

# Сохраняем отчет
migrator.save_report()

# Итог
print("\n" + "="*60)
print("ИТОГОВЫЙ ОТЧЕТ")
print("="*60)

for i, r in enumerate(results, 1):
    status = "[OK]" if r['success'] else "[ERROR]"
    print(f"\n{i}. {status} {r['url']}")
    print(f"   → {BITRIX_BASE}{r['bitrix_path']}")

success_count = sum(1 for r in results if r['success'])
error_count = len(results) - success_count

print(f"\n{'='*60}")
print(f"ВРЕМЯ: {int(hours)}ч {int(minutes)}м {int(seconds)}с")
print(f"ВСЕГО: {len(results)}")
print(f"УСПЕШНО: {success_count}")
print(f"ОШИБОК: {error_count}")
print(f"{'='*60}")

if success_count == len(results):
    print("\n✅ ВСЕ СТРАНИЦЫ МИГРИРОВАНЫ!")
elif success_count > len(results) / 2:
    print(f"\n[OK] БОЛЬШИНСТВО СТРАНИЦ МИГРИРОВАНО ({success_count}/{len(results)})")
else:
    print(f"\n[WARN] МНОГО ОШИБОК ({error_count}/{len(results)})")

print(f"\n📁 ОТЧЕТ: {OUTPUT_DIR / 'migration_report.json'}")
