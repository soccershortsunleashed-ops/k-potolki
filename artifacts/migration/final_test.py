"""
ФИНАЛЬНЫЙ ТЕСТ: сохраняем с правильным sessid
"""

import requests
from bs4 import BeautifulSoup
import time

BITRIX_BASE = "https://k-potolki.intecwork1.ru"
BITRIX_USERNAME = "admin"
BITRIX_PASSWORD = "dTcyf05ghbikf"

TEST_CONTENT = "<p>ТЕСТОВЫЙ ТЕКСТ " + str(int(time.time())) + "</p>"
BITRIX_PATH = "/index.php"

print("="*60)
print("ФИНАЛЬНЫЙ ТЕСТ: Сохранение с sessid")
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

# Получаем форму с sessid
edit_url = f"{BITRIX_BASE}/bitrix/admin/public_file_edit.php"
params = {"site": "s1", "path": BITRIX_PATH}

response = session.get(edit_url, params=params, timeout=30)
soup = BeautifulSoup(response.text, 'html.parser')

# Извлекаем ВСЕ поля
form_data = {}
for inp in soup.find_all('input'):
    name = inp.get('name')
    value = inp.get('value', '')
    type_val = inp.get('type', 'text')
    if name:
        form_data[name] = value
        if 'sessid' in name.lower():
            print(f"    {name}: {value}")

# Также textarea (CONTENT)
for textarea in soup.find_all('textarea'):
    name = textarea.get('name')
    if name:
        # Не перезаписываем если уже есть
        if name not in form_data:
            form_data[name] = textarea.get_text()

print(f"\n[OK] Полей: {len(form_data)}")

# Заменяем контент
form_data['CONTENT'] = TEST_CONTENT
form_data['SAVE'] = 'Y'

print(f"\n[INFO] Контент: {TEST_CONTENT}")

# Сохраняем
print("\n[SEND] Сохранение...")
response = session.post(edit_url, params=params, data=form_data, timeout=30)

print(f"    Статус: {response.status_code}")
print(f"    Ответ: {len(response.content)} байт")

# Проверяем что в ответе
if b"reload" in response.content.lower():
    print("    [OK] Сервер принял (reload)")
elif b"ok" in response.content.lower():
    print("    [OK] Сервер принял (ok)")
else:
    print("    [WARN] Неясный ответ")

# Ждем немного
time.sleep(2)

# Проверяем главную
print("\n[CHECK] Проверка главной...")
check_response = session.get(f"{BITRIX_BASE}{BITRIX_PATH}", timeout=30)

if "ТЕСТОВЫЙ ТЕКСТ" in check_response.text:
    print("    [OK] Текст найден!")
    print(f"\n✅ УСПЕХ!")
else:
    print("    [ERROR] Текст НЕ найден")
    
    # Что на странице?
    check_soup = BeautifulSoup(check_response.text, 'html.parser')
    
    # Ищем в body
    body = check_soup.find('body')
    if body:
        text = body.get_text(strip=True)
        print(f"    Текст на странице: {len(text)} символов")
        print(f"    Первые 200: {text[:200]}")
