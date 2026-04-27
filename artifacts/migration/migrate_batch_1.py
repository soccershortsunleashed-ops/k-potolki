"""
Миграция первой пачки из 15 отсутствующих страниц
Приоритет: P1 (высокий)
"""

import sys
import csv
from pathlib import Path

# Добавляем путь к модулям
sys.path.insert(0, str(Path(__file__).parent))

from drupal_to_bitrix_migrator import (
    DonorScraper, BitrixUploader, PageMigrator,
    DOWNLOAD_DIR, OUTPUT_DIR, MEDIA_DIR,
    BITRIX_BASE, BITRIX_USERNAME, BITRIX_PASSWORD,
    DONOR_BASE, PROXY_CONFIG
)

# Первая пачка из 15 страниц (P1 приоритет)
BATCH_1_PAGES = [
    # po-oformleniyu (10 страниц)
    {
        'donor': "https://k-potolki.ru/po-oformleniyu/natyazhnoj-potolok-s-shumoizolyatsiej",
        'bitrix': "/po-oformleniyu/natyazhnoj-potolok-s-shumoizolyatsiej/index.php",
    },
    {
        'donor': "https://k-potolki.ru/po-oformleniyu/natyazhnoj-potolok-zvjozdnoe-nebo",
        'bitrix': "/po-oformleniyu/natyazhnoj-potolok-zvjozdnoe-nebo/index.php",
    },
    {
        'donor': "https://k-potolki.ru/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu",
        'bitrix': "/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php",
    },
    {
        'donor': "https://k-potolki.ru/po-oformleniyu/natyazhnye-potolki-so-svetovymi-liniyami",
        'bitrix': "/po-oformleniyu/natyazhnye-potolki-so-svetovymi-liniyami/index.php",
    },
    {
        'donor': "https://k-potolki.ru/po-oformleniyu/paryaschie-natyazhnye-potolki",
        'bitrix': "/po-oformleniyu/paryaschie-natyazhnye-potolki/index.php",
    },
    {
        'donor': "https://k-potolki.ru/po-oformleniyu/poluprozrachnye-natyazhnye-potolki",
        'bitrix': "/po-oformleniyu/poluprozrachnye-natyazhnye-potolki/index.php",
    },
    {
        'donor': "https://k-potolki.ru/po-oformleniyu/slot-linii",
        'bitrix': "/po-oformleniyu/slot-linii/index.php",
    },
    {
        'donor': "https://k-potolki.ru/po-oformleniyu/tenevye-natyazhnye-potolki",
        'bitrix': "/po-oformleniyu/tenevye-natyazhnye-potolki/index.php",
    },
    {
        'donor': "https://k-potolki.ru/po-oformleniyu/trekovaya-sistema",
        'bitrix': "/po-oformleniyu/trekovaya-sistema/index.php",
    },
    {
        'donor': "https://k-potolki.ru/po-oformleniyu/tsvetnye-potolki",
        'bitrix': "/po-oformleniyu/tsvetnye-potolki/index.php",
    },
    # katalog (5 страниц)
    {
        'donor': "https://k-potolki.ru/katalog/foto",
        'bitrix': "/katalog/foto/index.php",
    },
    {
        'donor': "https://k-potolki.ru/katalog/idei-natyazhnogo-potolka",
        'bitrix': "/katalog/idei-natyazhnogo-potolka/index.php",
    },
    {
        'donor': "https://k-potolki.ru/katalog/nashi-raboty",
        'bitrix': "/katalog/nashi-raboty/index.php",
    },
    {
        'donor': "https://k-potolki.ru/katalog/natyazhnye-potolki-video",
        'bitrix': "/katalog/natyazhnye-potolki-video/index.php",
    },
    {
        'donor': "https://k-potolki.ru/katalog/sliv-vody",
        'bitrix': "/katalog/sliv-vody/index.php",
    },
]


def main():
    print("="*60)
    print("МИГРАЦИЯ ПАЧКИ #1 (15 страниц)")
    print("Приоритет: P1 (высокий)")
    print("="*60)
    print(f"\n[PROXY] Прокси: {PROXY_CONFIG.get('https', 'N/A')}")
    
    # Создаем директории
    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    MEDIA_DIR.mkdir(parents=True, exist_ok=True)
    
    # Инициализация
    print("\n[INIT] Инициализация компонентов...")
    scraper = DonorScraper(DONOR_BASE, DOWNLOAD_DIR, MEDIA_DIR)
    uploader = BitrixUploader(BITRIX_BASE, BITRIX_USERNAME, BITRIX_PASSWORD)
    
    # Авторизация в Битрикс
    print("\n[AUTH] Авторизация в Битрикс...")
    if not uploader.login():
        print("[ERROR] Не удалось авторизоваться в Битрикс")
        return
    
    # Создаем мигратор
    migrator = PageMigrator(scraper, uploader)
    
    # Миграция
    print(f"\n[PLAN] Запланировано страниц: {len(BATCH_1_PAGES)}")
    
    results = []
    for i, page in enumerate(BATCH_1_PAGES, 1):
        print(f"\n{'#'*60}")
        print(f"# СТРАНИЦА {i}/{len(BATCH_1_PAGES)}")
        print(f"{'#'*60}")
        
        success = migrator.migrate(
            donor_url=page['donor'],
            bitrix_path=page['bitrix'],
            download_media=True,
            upload_media_to_bitrix=True,
            preserve_forms=True,
            extract_seo=True  # SEO включено!
        )
        
        results.append({
            'url': page['donor'],
            'bitrix_path': page['bitrix'],
            'success': success
        })
        
        # Пауза между запросами
        if i < len(BATCH_1_PAGES):
            print("\n[PAUSE] Пауза 3 секунды...")
            import time
            time.sleep(3)
    
    # Сохраняем отчет
    migrator.save_report()
    
    # Итоговый отчет
    print("\n" + "="*60)
    print("ИТОГОВЫЙ ОТЧЕТ - ПАЧКА #1")
    print("="*60)
    
    for result in results:
        status = "[OK]" if result['success'] else "[ERROR]"
        bitrix_url = f"{BITRIX_BASE}{result['bitrix_path']}"
        print(f"\n{status} {result['url']}")
        print(f"     → {bitrix_url}")
    
    success_count = sum(1 for r in results if r['success'])
    print(f"\n{'='*60}")
    print(f"ВСЕГО: {len(results)}")
    print(f"УСПЕШНО: {success_count}")
    print(f"ОШИБОК: {len(results) - success_count}")
    print(f"{'='*60}")
    
    # Рекомендации
    print("\n[RECOMMENDATIONS] Следующие шаги:")
    print("  1. Проверьте загруженные страницы на тестовом сайте")
    print("  2. Запустите генерацию 301-редиректов (seo_tools.py)")
    print("  3. Подготовьте следующую пачку страниц")


if __name__ == "__main__":
    main()
