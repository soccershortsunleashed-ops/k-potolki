"""
ЗАГРУЗКА через multipart/form-data
"""

import requests
from bs4 import BeautifulSoup
from pathlib import Path

BITRIX_BASE = "https://k-potolki.intecwork1.ru"
BITRIX_USERNAME = "admin"
BITRIX_PASSWORD = "dTcyf05ghbikf"

CLEANED_FILE = Path("C:/Users/konst/Проекты/site_audit/Потолки/artifacts/migration/test_output/03_cleaned.html")
BITRIX_PATH = "/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php"

print("="*60)
print("ЗАГРУЗКА ЧЕРЕЗ MULTIPART/FORM-DATA")
print("="*60)

# Читаем контент
content = CLEANED_FILE.read_text(encoding='utf-8')
print(f"\n[1] Контент: {len(content)} байт")

# Авторизация
print("\n[2] Авторизация...")
session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0",
})

login_url = f"{BITRIX_BASE}/bitrix/admin/index.php"
session.get(login_url, timeout=30)

auth_data = {
    "AUTH_FORM": "Y",
    "TYPE": "AUTH",
    "USER_LOGIN": BITRIX_USERNAME,
    "USER_PASSWORD": BITRIX_PASSWORD,
    "USER_REMEMBER": "Y",
    "Login": "Войти",
}

response = session.post(login_url, data=auth_data, timeout=30, allow_redirects=True)
print(f"    Авторизация: {'OK' if 'admin' in str(response.url) else 'ERROR'}")

# Получаем форму
print("\n[3] Получение формы...")
edit_url = f"{BITRIX_BASE}/bitrix/admin/public_file_edit.php"
params = {"site": "s1", "path": BITRIX_PATH}

response = session.get(edit_url, params=params, timeout=30)
soup = BeautifulSoup(response.text, 'html.parser')

# Извлекаем hidden поля
form_data = {}
for inp in soup.find_all('input', type='hidden'):
    name = inp.get('name')
    value = inp.get('value', '')
    if name and name not in ['CONTENT', 'fCONTENT']:  # Исключаем поле контента
        form_data[name] = value

print(f"    Полей: {len(form_data)}")

# Подготовка данных для multipart
# Битрикс ожидает контент в поле 'CONTENT'
title = "Натяжные потолки с фотопечатью"

multipart_data = {
    'site': 's1',
    'path': BITRIX_PATH,
    'CONTENT': content,  # Строка UTF-8
    'SAVE': 'Y',
    'mode': 'public',
    'TITLE': title,
    'PAGE_TITLE': title,
    'DESCRIPTION': 'Натяжные потолки с фотопечатью',
    'NAV_CHAIN': title,
}

# Добавляем hidden поля
for key, value in form_data.items():
    if key not in multipart_data:
        multipart_data[key] = value

print(f"    Полей для отправки: {len(multipart_data)}")
print(f"    Контент: {len(content)} байт")

# Сохраняем
print("\n[4] Сохранение (multipart)...")
response = session.post(edit_url, params=params, data=multipart_data, timeout=60)

print(f"    Статус: {response.status_code}")
print(f"    Ответ: {len(response.content)} байт")

# Проверяем
print("\n[5] Проверка страницы...")
check_url = f"{BITRIX_BASE}{BITRIX_PATH}"
check_response = session.get(check_url, timeout=30)

if "Стать яркой деталью" in check_response.text:
    print("    [OK] Текст НАЙДЕН!")
    print(f"\n✅ ЗАГРУЗКА УСПЕШНА!")
    print(f"\n📍 {check_url}")
else:
    print("    [ERROR] Текст НЕ найден")
    
    # Что на странице?
    check_soup = BeautifulSoup(check_response.text, 'html.parser')
    h1 = check_soup.find('h1')
    if h1:
        print(f"    H1: {h1.get_text(strip=True)[:100]}")
    
    # Сохраняем для анализа
    with open("check_after_upload.html", "w", encoding="utf-8") as f:
        f.write(check_response.text)
    print(f"    Сохранено: check_after_upload.html")
