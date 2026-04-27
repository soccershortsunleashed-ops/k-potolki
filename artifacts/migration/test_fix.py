"""
ТЕСТОВОЕ исправление миграции ОДНОЙ страницы
Проверка: кодировка UTF-8 + извлечение контента
"""

import sys
from pathlib import Path
import json

sys.path.insert(0, str(Path(__file__).parent))

from drupal_to_bitrix_migrator import (
    DonorScraper, BitrixUploader, PageMigrator, DrupalCleaner,
    DOWNLOAD_DIR, OUTPUT_DIR, MEDIA_DIR,
    BITRIX_BASE, BITRIX_USERNAME, BITRIX_PASSWORD,
    DONOR_BASE
)

# Тестовая страница
TEST_PAGE = {
    'donor': "https://k-potolki.ru/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu",
    'bitrix': "/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php",
}


def test_content_extraction():
    """Тест извлечения контента"""
    print("="*60)
    print("ТЕСТ 1: Извлечение контента")
    print("="*60)
    
    scraper = DonorScraper(DONOR_BASE, DOWNLOAD_DIR, MEDIA_DIR)
    
    # Скачиваем HTML
    html = scraper.fetch_page(TEST_PAGE['donor'])
    if not html:
        print("[ERROR] Не удалось скачать страницу")
        return False
    
    print(f"[OK] HTML скачан: {len(html)} символов")
    
    # Извлекаем контент
    cleaner = DrupalCleaner()
    content = cleaner.extract_main_content(html)
    
    print(f"[OK] Контент извлечен: {len(content)} символов")
    
    # Проверяем что контент не пустой
    if len(content) < 100:
        print("[ERROR] Контент слишком короткий!")
        return False
    
    # Проверяем наличие текста
    soup = BeautifulSoup(content, 'html.parser')
    text = soup.get_text(strip=True)
    
    if len(text) < 50:
        print("[ERROR] В контенте нет текста!")
        return False
    
    print(f"[OK] Текст в контенте: {len(text)} символов")
    print(f"[OK] Первые 200 символов: {text[:200]}...")
    
    # Сохраняем для проверки
    test_dir = OUTPUT_DIR / "test"
    test_dir.mkdir(parents=True, exist_ok=True)
    (test_dir / "content.html").write_text(content, encoding='utf-8')
    (test_dir / "content_text.txt").write_text(text, encoding='utf-8')
    
    print(f"[OK] Контент сохранен в: {test_dir}")
    
    return True


def test_encoding():
    """Тест кодировки UTF-8"""
    print("\n" + "="*60)
    print("ТЕСТ 2: Кодировка UTF-8")
    print("="*60)
    
    from seo_extractor import extract_seo_from_html
    
    scraper = DonorScraper(DONOR_BASE, DOWNLOAD_DIR, MEDIA_DIR)
    html = scraper.fetch_page(TEST_PAGE['donor'])
    
    # Извлекаем SEO
    seo_data = extract_seo_from_html(html, TEST_PAGE['donor'])
    
    title = seo_data['bitrix_fields'].get('TITLE', '')
    description = seo_data['bitrix_fields'].get('DESCRIPTION', '')
    
    print(f"[OK] TITLE: {title}")
    print(f"[OK] DESCRIPTION: {description[:100]}...")
    
    # Проверяем что нет кракозябр
    if 'Рќ' in title or 'Р°' in title:
        print("[ERROR] Кодировка нарушена!")
        return False
    
    print("[OK] Кодировка корректная")
    
    return True


def test_full_migration():
    """Полный тест миграции"""
    print("\n" + "="*60)
    print("ТЕСТ 3: Полная миграция")
    print("="*60)
    
    scraper = DonorScraper(DONOR_BASE, DOWNLOAD_DIR, MEDIA_DIR)
    uploader = BitrixUploader(BITRIX_BASE, BITRIX_USERNAME, BITRIX_PASSWORD)
    
    # Авторизация
    if not uploader.login():
        print("[ERROR] Не удалось авторизоваться")
        return False
    
    migrator = PageMigrator(scraper, uploader)
    
    success = migrator.migrate(
        donor_url=TEST_PAGE['donor'],
        bitrix_path=TEST_PAGE['bitrix'],
        download_media=False,  # Не скачиваем медиа для скорости
        upload_media_to_bitrix=False,
        preserve_forms=True,
        extract_seo=True
    )
    
    if success:
        print("[OK] Миграция успешна!")
        print(f"[OK] Страница: {BITRIX_BASE}{TEST_PAGE['bitrix']}")
    else:
        print("[ERROR] Миграция не удалась!")
    
    return success


if __name__ == "__main__":
    from bs4 import BeautifulSoup
    
    print("="*60)
    print("ТЕСТИРОВАНИЕ ИСПРАВЛЕНИЙ")
    print("="*60)
    
    # Тест 1: Извлечение контента
    test1 = test_content_extraction()
    
    # Тест 2: Кодировка
    test2 = test_encoding()
    
    # Тест 3: Полная миграция
    test3 = test_full_migration()
    
    # Итог
    print("\n" + "="*60)
    print("ИТОГИ ТЕСТИРОВАНИЯ")
    print("="*60)
    print(f"Тест 1 (Контент):   {'✅ PASS' if test1 else '❌ FAIL'}")
    print(f"Тест 2 (Кодировка): {'✅ PASS' if test2 else '❌ FAIL'}")
    print(f"Тест 3 (Миграция):  {'✅ PASS' if test3 else '❌ FAIL'}")
    print("="*60)
    
    if test1 and test2 and test3:
        print("\n✅ ВСЕ ТЕСТЫ ПРОЙДЕНЫ! Можно запускать полную миграцию.")
    else:
        print("\n❌ НЕКОТОРЫЕ ТЕСТЫ НЕ ПРОЙДЕНЫ. Нужно исправить ошибки.")
