"""
ЗАГРУЗКА через REST API Битрикс
"""

import requests
import json
from pathlib import Path

# Конфигурация
BITRIX_BASE = "https://k-potolki.intecwork1.ru"
BITRIX_USERNAME = "admin"
BITRIX_PASSWORD = "dTcyf05ghbikf"

# Контент
CLEANED_FILE = Path("C:/Users/konst/Проекты/site_audit/Потолки/artifacts/migration/test_output/03_cleaned.html")
BITRIX_PATH = "/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php"

print("="*60)
print("ЗАГРУЗКА ЧЕРЕЗ REST API")
print("="*60)

# Читаем контент
content = CLEANED_FILE.read_text(encoding='utf-8')
print(f"\n[1] Контент: {len(content)} байт")

# 1. Получаем sessid
print("\n[2] Получение sessid...")
session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})

# Сначала авторизация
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
print("    Авторизация: OK" if 'admin' in response.url else "    Авторизация: ERROR")

# Получаем sessid из страницы редактирования
edit_url = f"{BITRIX_BASE}/bitrix/admin/public_file_edit.php"
params = {"site": "s1", "path": BITRIX_PATH}

response = session.get(edit_url, params=params, timeout=30)
sessid = None

# Ищем sessid в HTML
import re
match = re.search(r'sessid[\'"]\s*:\s*[\'"]([a-f0-9]+)', response.text)
if match:
    sessid = match.group(1)
    print(f"    sessid: {sessid}")
else:
    # Ищем в форме
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')
    sessid_input = soup.find('input', {'name': 'sessid'})
    if sessid_input:
        sessid = sessid_input.get('value')
        print(f"    sessid (form): {sessid}")
    else:
        print("    [ERROR] sessid не найден!")
        exit(1)

# 2. Загружаем через AJAX API
print("\n[3] Загрузка через AJAX...")

ajax_url = f"{BITRIX_BASE}/bitrix/admin/public_file_edit.php"

# Формируем данные
data = {
    "site": "s1",
    "path": BITRIX_PATH,
    "sessid": sessid,
    "CONTENT": content,
    "SAVE": "Y",
    "apply": "",
    "RETURN": "Y",  # Важно! Возвращаем результат
    "mode": "public",
}

# Заголовки для AJAX
headers = {
    "X-Requested-With": "XMLHttpRequest",
    "Content-Type": "application/x-www-form-urlencoded",
}

response = session.post(ajax_url, params=params, data=data, headers=headers, timeout=30)

print(f"    Статус: {response.status_code}")

# Проверяем ответ
try:
    result = response.json()
    print(f"    Ответ JSON: {result.get('status', 'N/A')}")
    
    if result.get('status') == 'OK' or result.get('success'):
        print("\n✅ ЗАГРУЗКА УСПЕШНА!")
        print(f"\n📍 Проверьте: {BITRIX_BASE}{BITRIX_PATH}")
    else:
        print(f"\n[WARN] Статус: {result}")
        
except:
    # Не JSON, проверяем HTML
    if b"OK" in response.content or b"success" in response.content.lower():
        print("\n✅ ЗАГРУЗКА УСПЕШНА!")
        print(f"\n📍 Проверьте: {BITRIX_BASE}{BITRIX_PATH}")
    else:
        print(f"\n[ERROR] Неизвестный ответ")
        print(f"    Длина: {len(response.content)}")
        # Сохраняем ответ
        with open("ajax_response.txt", "wb") as f:
            f.write(response.content)
        print(f"    Сохранено: ajax_response.txt")
