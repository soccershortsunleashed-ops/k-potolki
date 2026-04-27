"""
ТЕСТ: Извлечение контента с #catalog-item-page
"""

import sys
from pathlib import Path
import re # Not directly used in the current version, but kept for potential future use or if used indirectly by BeautifulSoup
from bs4 import BeautifulSoup

from drupal_to_bitrix_migrator import DrupalCleaner

# Читаем оригинальный HTML
original_path = Path("bitrix-ready/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index/original.html")
if not original_path.exists():
    print(f"[ERROR] Файл не найден: {original_path}")
    sys.exit(1) # Using sys.exit as suggested by pylint

html = original_path.read_text(encoding='utf-8')
print(f"[INFO] Оригинальный HTML: {len(html)} байт")

# Создаем чистильщик
cleaner = DrupalCleaner()

# Шаг 1: Очистка
print("\n[STEP 1] Очистка от Drupal-артефактов...")
cleaned = cleaner.clean(html, preserve_forms=True)
print(f"[INFO] После очистки: {len(cleaned)} байт")

# Шаг 2: Извлечение контента
print("\n[STEP 2] Извлечение основного контента...")
content = cleaner.extract_main_content(cleaned)
print(f"[INFO] Контент: {len(content)} байт")

# Проверка: есть ли текст?
soup = BeautifulSoup(content, 'html.parser')
text = soup.get_text(' ', strip=True)
print(f"[INFO] Текст: {len(text)} символов")

# Проверка: есть ли каталог?
if '#catalog-item-page' in content or 'catalog-item-row' in content:
    print("[OK] catalog-item-page найден!")
else:
    # Ищем в content div с id=catalog-item-page
    catalog_div = soup.find('div', id='catalog-item-page')
    if catalog_div:
        print("[OK] catalog-item-page найден в контенте!")
    else:
        print("[WARN] catalog-item-page НЕ найден")

# Проверка: есть ли параграфы?
p_count = len(soup.find_all('p'))
print(f"[INFO] Параграфов <p>: {p_count}")

# Проверка: есть ли заголовки?
h_count = len(soup.find_all(['h1', 'h2', 'h3']))
print(f"[INFO] Заголовков <h1-h3>: {h_count}")

# Вывод первых 500 символов текста
print("\n[PREVIEW] Первые 500 символов:")
print("-" * 60)
print(text[:500])
print("-" * 60)

# Сохраняем результат
test_output = Path("bitrix-ready/test_content.html")
test_output.write_text(content, encoding='utf-8')
print(f"\n[SAVE] Контент сохранен: {test_output}")

if len(text) > 1000:
    print("\n✅ КОНТЕНТ ИЗВЛЕЧЕН УСПЕШНО!")
else:
    print("\n❌ КОНТЕНТ ПУСТОЙ ИЛИ МАЛЕНЬКИЙ!")
