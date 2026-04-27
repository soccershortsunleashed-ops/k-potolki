"""
ОТЛАДКА: смотрим что отвечает сервер
"""

import requests
from bs4 import BeautifulSoup
from pathlib import Path

BITRIX_BASE = "https://k-potolki.intecwork1.ru"
BITRIX_USERNAME = "admin"
BITRIX_PASSWORD = "dTcyf05ghbikf"

CLEANED_FILE = Path("C:/Users/konst/Проекты/site_audit/Потолки/artifacts/migration/test_output/03_cleaned.html")
BITRIX_PATH = "/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php"

content = CLEANED_FILE.read_text(encoding='utf-8')
title = "Натяжные потолки с фотопечатью"

print("="*60)
print("ОТЛАДКА ЗАГРУЗКИ")
print("="*60)

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})

# Авторизация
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

session.post(login_url, data=auth_data, timeout=30, allow_redirects=True)
print("\n[OK] Авторизация")

# Получаем форму
edit_url = f"{BITRIX_BASE}/bitrix/admin/public_file_edit.php"
params = {"site": "s1", "path": BITRIX_PATH}

response = session.get(edit_url, params=params, timeout=30)
soup = BeautifulSoup(response.text, 'html.parser')

# Извлекаем hidden поля
form_data = {}
for inp in soup.find_all('input', type='hidden'):
    name = inp.get('name')
    value = inp.get('value', '')
    if name:
        form_data[name] = value

print(f"[OK] Получены поля: {len(form_data)} шт.")

# Добавляем контент
form_data['CONTENT'] = content
form_data['SAVE'] = 'Y'
form_data['mode'] = 'public'
form_data['TITLE'] = title
form_data['PAGE_TITLE'] = title

print(f"[OK] Контент добавлен: {len(content)} байт")

# Отправляем
print("\n[SEND] POST запрос...")
response = session.post(edit_url, params=params, data=form_data, timeout=60)

print(f"\nСтатус: {response.status_code}")
print(f"Размер ответа: {len(response.content)} байт")
print(f"Заголовки: {dict(response.headers)}")

# Сохраняем полный ответ
with open("debug_response.bin", "wb") as f:
    f.write(response.content)
print(f"\n[SAVE] debug_response.bin")

# Проверяем что в ответе
if response.content.startswith(b'\xef\xbb\xbf'):  # BOM
    print("[INFO] Ответ имеет BOM маркер")

try:
    text = response.content.decode('utf-8')
    print(f"\nТекст ответа ({len(text)} символов):")
    print("-"*60)
    print(text[:500])
    print("-"*60)
except:
    print("\n[WARN] Не UTF-8 ответ")

# Проверяем редирект
print(f"\nFinal URL: {response.url}")
print(f"History: {response.history}")
