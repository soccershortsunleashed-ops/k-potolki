"""
ФИНАЛЬНАЯ миграция первой пачки (15 страниц)
ИСПРАВЛЕНИЯ:
1. ✅ Правильное извлечение контента (art-postcontent)
2. ✅ Кодировка UTF-8 везде
3. ✅ Сначала очистка, потом извлечение контента
"""

import sys
from pathlib import Path
import time

sys.path.insert(0, str(Path(__file__).parent))

from drupal_to_bitrix_migrator import (
    DonorScraper, BitrixUploader, PageMigrator,
    DOWNLOAD_DIR, OUTPUT_DIR, MEDIA_DIR,
    BITRIX_BASE, BITRIX_USERNAME, BITRIX_PASSWORD,
    DONOR_BASE, PROXY_CONFIG
)

# Первая пачка из 15 страниц
BATCH_1_FINAL = [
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
    {'donor': "https://k-potolki.ru/katalog/foto", 'bitrix': "/katalog/foto/index.php"},
    {'donor': "https://k-potolki.ru/katalog/idei-natyazhnogo-potolka", 'bitrix': "/katalog/idei-natyazhnogo-potolka/index.php"},
    {'donor': "https://k-potolki.ru/katalog/nashi-raboty", 'bitrix': "/katalog/nashi-raboty/index.php"},
    {'donor': "https://k-potolki.ru/katalog/natyazhnye-potolki-video", 'bitrix': "/katalog/natyazhnye-potolki-video/index.php"},
    {'donor': "https://k-potolki.ru/katalog/sliv-vody", 'bitrix': "/katalog/sliv-vody/index.php"},
]


def main():
    print("="*60)
    print("ФИНАЛЬНАЯ МИГРАЦИЯ ПАЧКИ #1 (15 страниц)")
    print("ИСПРАВЛЕНИЯ: Контент + Кодировка UTF-8")
    print("="*60)
    print(f"\n[PROXY] {PROXY_CONFIG.get('https', 'N/A')}")
    
    # Директории
    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    MEDIA_DIR.mkdir(parents=True, exist_ok=True)
    
    # Инициализация
    print("\n[INIT] Инициализация...")
    scraper = DonorScraper(DONOR_BASE, DOWNLOAD_DIR, MEDIA_DIR)
    uploader = BitrixUploader(BITRIX_BASE, BITRIX_USERNAME, BITRIX_PASSWORD)
    
    if not uploader.login():
        print("[ERROR] Авторизация не удалась")
        return
    
    migrator = PageMigrator(scraper, uploader, OUTPUT_DIR, MEDIA_DIR, PROXY_CONFIG)
    
    # Миграция
    print(f"\n[PLAN] Страниц: {len(BATCH_1_FINAL)}")
    
    results = []
    for i, page in enumerate(BATCH_1_FINAL, 1):
        print(f"\n{'#'*60}")
        print(f"# СТРАНИЦА {i}/{len(BATCH_1_FINAL)}")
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
        
        if i < len(BATCH_1_FINAL):
            print("\n[PAUSE] 3 секунды...")
            time.sleep(3)
    
    migrator.save_report()
    
    # Итог
    print("\n" + "="*60)
    print("ИТОГОВЫЙ ОТЧЕТ")
    print("="*60)
    
    for r in results:
        status = "[OK]" if r['success'] else "[ERROR]"
        print(f"\n{status} {r['url']}")
        print(f"     -> {BITRIX_BASE}{r['bitrix_path']}")
    
    success_count = sum(1 for r in results if r['success'])
    print(f"\n{'='*60}")
    print(f"ВСЕГО: {len(results)}")
    print(f"УСПЕШНО: {success_count}")
    print(f"ОШИБОК: {len(results) - success_count}")
    print(f"{'='*60}")

    if success_count == len(results):
        print("\n[OK] ВСЕ СТРАНИЦЫ МИГРИРОВАНЫ!")
        print("\n[CHECK] Проверьте на сайте:")
        for r in results:
            print(f"  - {BITRIX_BASE}{r['bitrix_path']}")


if __name__ == "__main__":
    main()
