"""
ТЕСТ - сохраняем контент в файл для проверки
"""

import re
from pathlib import Path
import requests
from bs4 import BeautifulSoup

# Конфигурация
DONOR_URL = "https://k-potolki.ru/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu"
TEST_DIR = Path("C:/Users/konst/Проекты/site_audit/Потолки/artifacts/migration/test_output")
TEST_DIR.mkdir(parents=True, exist_ok=True)

# Прокси (отключено если проблемы)
PROXY_CONFIG = {
    'http': 'http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/',
    'https': 'http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/',
}

print("="*60)
print("ТЕСТ: Извлечение и сохранение контента")
print("="*60)

# 1. Скачиваем
print("\n[1] Скачивание...")
session = requests.Session()
# session.proxies.update(PROXY_CONFIG)  # Отключено
session.headers.update({"User-Agent": "Mozilla/5.0"})

response = session.get(DONOR_URL, timeout=120)
html = response.text
print(f"    Оригинал: {len(html)} байт")

# 2. Сохраняем оригинал
(TEST_DIR / "01_original.html").write_text(html, encoding='utf-8')
print(f"    Сохранено: {TEST_DIR / '01_original.html'}")

# 3. Извлекаем catalog-item-page
print("\n[2] Извлечение catalog-item-page...")
soup = BeautifulSoup(html, 'html.parser')
content_div = soup.find('div', id='catalog-item-page')

if content_div:
    content = str(content_div)
    print(f"    Размер: {len(content)} байт")
    (TEST_DIR / "02_catalog_item_page.html").write_text(content, encoding='utf-8')
    print(f"    Сохранено: {TEST_DIR / '02_catalog_item_page.html'}")
    
    # 4. Очищаем
    print("\n[3] Очистка...")
    
    # Удаляем HTML-комментарии
    content = re.sub(r'<!--.*?-->', '', content, flags=re.DOTALL)
    
    # Удаляем <pre> блоки
    content = re.sub(r'<pre[^>]*>.*?</pre>', '', content, flags=re.DOTALL)
    
    # Удаляем THEME DEBUG и прочий мусор
    content = re.sub(r'THEME DEBUG.*?<!-- END OUTPUT', '', content, flags=re.DOTALL)
    content = re.sub(r'CALL:.*?\n', '', content)
    content = re.sub(r'FILE NAME SUGGESTIONS:.*?\n', '', content)
    content = re.sub(r'BEGIN OUTPUT.*?\n', '', content)
    content = re.sub(r'array\([^)]+\)\s*\{[^}]+\}', '', content, flags=re.DOTALL)
    
    # Удаляем лишние пустые строки
    content = re.sub(r'\n\s*\n\s*\n', '\n', content)
    content = content.strip()
    
    print(f"    После очистки: {len(content)} байт")
    (TEST_DIR / "03_cleaned.html").write_text(content, encoding='utf-8')
    print(f"    Сохранено: {TEST_DIR / '03_cleaned.html'}")
    
    # 5. Проверяем текст
    print("\n[4] Проверка текста...")
    text_soup = BeautifulSoup(content, 'html.parser')
    text = text_soup.get_text(strip=True)
    print(f"    Текст: {len(text)} символов")
    
    (TEST_DIR / "04_text.txt").write_text(text, encoding='utf-8')
    print(f"    Сохранено: {TEST_DIR / '04_text.txt'}")
    
    print("\n" + "="*60)
    print("ПЕРВЫЕ 500 СИМВОЛОВ ТЕКСТА:")
    print("="*60)
    print(text[:500])
    print("="*60)
    
    print("\n✅ ФАЙЛЫ СОХРАНЕНЫ!")
    print(f"\n📁 ОТКРОЙТЕ: {TEST_DIR}")
    print("\n📄 Файлы:")
    print("   01_original.html - оригинал страницы")
    print("   02_catalog_item_page.html - извлеченный блок")
    print("   03_cleaned.html - после очистки (ЭТО загружать в Битрикс)")
    print("   04_text.txt - чистый текст для проверки")
    
else:
    print("    [ERROR] catalog-item-page не найден!")
