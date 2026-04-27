"""
МИГРАЦИЯ ОДНОЙ ТЕСТОВОЙ СТРАНИЦЫ
Используем drupal_to_bitrix_migrator.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from drupal_to_bitrix_migrator import (
    DonorScraper, BitrixUploader, PageMigrator,
    DOWNLOAD_DIR, OUTPUT_DIR, MEDIA_DIR,
    BITRIX_BASE, BITRIX_USERNAME, BITRIX_PASSWORD,
    DONOR_BASE
)

# ОДНА тестовая страница
TEST_PAGE = {
    'donor': "https://k-potolki.ru/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu",
    'bitrix': "/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php",
}

print("="*60)
print("ТЕСТОВАЯ МИГРАЦИЯ - ОДНА СТРАНИЦА")
print("="*60)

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

# Мигратор
migrator = PageMigrator(scraper, uploader, OUTPUT_DIR, MEDIA_DIR, {}) # Added output_dir, media_dir, proxy_config

# Миграция
print(f"\n[START] Миграция:")
print(f"  Донор:   {TEST_PAGE['donor']}")
print(f"  Битрикс: {TEST_PAGE['bitrix']}")

success = migrator.migrate(
    donor_url=TEST_PAGE['donor'],
    bitrix_path=TEST_PAGE['bitrix'],
    download_media=True,
    upload_media_to_bitrix=True,
    preserve_forms=True,
    extract_seo=True
)

# Итог
print("\n" + "="*60)
print("ИТОГ")
print("="*60)

if success:
    print("✅ МИГРАЦИЯ УСПЕШНА!")
    print(f"\n📍 ПРОВЕРЬТЕ: {BITRIX_BASE}{TEST_PAGE['bitrix']}")
    print("\n[CHECK] Что проверять:")
    print("  1. Текст отображается")
    print("  2. Изображения на месте")
    print("  3. Формы работают")
else:
    print("❌ МИГРАЦИЯ НЕ УДАЛАСЬ")

print("="*60)
