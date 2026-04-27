"""
ЗАГРУЗКА подготовленного контента в Битрикс
"""

import requests
from bs4 import BeautifulSoup
from pathlib import Path

# Конфигурация
BITRIX_BASE = "https://k-potolki.intecwork1.ru"
BITRIX_USERNAME = "admin"
BITRIX_PASSWORD = "dTcyf05ghbikf"

# Путь к подготовленному файлу
CLEANED_FILE = Path("C:/Users/konst/Проекты/site_audit/Потолки/artifacts/migration/test_output/03_cleaned.html")
BITRIX_PATH = "/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php"

print("="*60)
print("ЗАГРУЗКА КОНТЕНТА В БИТРИКС")
print("="*60)

# Читаем подготовленный контент
if not CLEANED_FILE.exists():
    print(f"[ERROR] Файл не найден: {CLEANED_FILE}")
    exit(1)

content = CLEANED_FILE.read_text(encoding='utf-8')
print(f"\n[1] Контент загружен: {len(content)} байт")

# Извлекаем заголовок
soup = BeautifulSoup(content, 'html.parser')
h1 = soup.find('h1')
title = h1.get_text(strip=True) if h1 else "Натяжные потолки с фотопечатью"
print(f"[2] Заголовок: {title}")

# Авторизация в Битрикс
print("\n[3] Авторизация...")
session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})

login_url = f"{BITRIX_BASE}/bitrix/admin/index.php"

# GET для сессии
session.get(login_url, timeout=30)

# POST авторизация
data = {
    "AUTH_FORM": "Y",
    "TYPE": "AUTH",
    "USER_LOGIN": BITRIX_USERNAME,
    "USER_PASSWORD": BITRIX_PASSWORD,
    "USER_REMEMBER": "Y",
    "Login": "Войти",
}

response = session.post(login_url, data=data, timeout=30, allow_redirects=True)

if 'bitrix-admin-panel' in response.text.lower() or 'admin' in response.url:
    print("    [OK] Авторизация успешна")
else:
    print("    [ERROR] Авторизация не удалась")
    exit(1)

# Загрузка страницы
print("\n[4] Загрузка страницы...")
edit_url = f"{BITRIX_BASE}/bitrix/admin/public_file_edit.php"
params = {"site": "s1", "path": BITRIX_PATH}

# GET для получения формы и sessid
response = session.get(edit_url, params=params, timeout=30)
soup = BeautifulSoup(response.text, 'html.parser')

# Извлекаем hidden поля
form_data = {}
for inp in soup.find_all('input', type='hidden'):
    name = inp.get('name')
    value = inp.get('value', '')
    if name:
        form_data[name] = value

print(f"    Получены поля формы: {len(form_data)} шт.")

# Добавляем наш контент
form_data['CONTENT'] = content
form_data['SAVE'] = 'Y'
form_data['TITLE'] = title
form_data['DESCRIPTION'] = 'Натяжные потолки с фотопечатью по низкой цене в Москве. Каталог, фото, цены. Установка под ключ.'
form_data['PAGE_TITLE'] = title
form_data['NAV_CHAIN'] = title
form_data['mode'] = 'public'

print(f"    Контент: {len(content)} байт")
print(f"    TITLE: {title}")

# POST сохраняем
response = session.post(edit_url, params=params, data=form_data, timeout=30)

if response.status_code == 200:
    print(f"\n    [OK] Страница загружена!")
    print(f"\n{'='*60}")
    print(f"📍 ССЫЛКА ДЛЯ ПРОВЕРКИ:")
    print(f"   {BITRIX_BASE}{BITRIX_PATH}")
    print(f"{'='*60}")
    print(f"\n✅ ЧТО ДОЛЖНО БЫТЬ НА СТРАНИЦЕ:")
    print(f"   - Заголовок H1: {title}")
    print(f"   - Текст: ~10,000 символов")
    print(f"   - Изображения: галерея")
    print(f"   - Цены: от 3570 р./кв.м")
    print(f"   - Форма: Заказать")
else:
    print(f"\n    [ERROR] Ошибка: {response.status_code}")
    exit(1)
