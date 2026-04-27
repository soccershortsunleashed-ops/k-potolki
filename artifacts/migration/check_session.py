"""
ПРОВЕРКА: работает ли сессия после авторизации
"""

import requests
from bs4 import BeautifulSoup

BITRIX_BASE = "https://k-potolki.intecwork1.ru"
BITRIX_USERNAME = "admin"
BITRIX_PASSWORD = "dTcyf05ghbikf"

print("="*60)
print("ПРОВЕРКА СЕССИИ")
print("="*60)

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})

# 1. Авторизация
print("\n[1] Авторизация...")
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

# Проверяем авторизацию
if 'bitrix-admin-panel' in response.text.lower() or 'admin' in response.url:
    print("    [OK] Авторизация успешна")
else:
    print("    [ERROR] Авторизация НЕ успешна")
    print(f"    URL: {response.url}")

# 2. Проверяем сессию на другой странице
print("\n[2] Проверка сессии...")
panel_url = f"{BITRIX_BASE}/bitrix/admin/"
response = session.get(panel_url, timeout=30)

if response.status_code == 200:
    print(f"    [OK] Статус: {response.status_code}")
    print(f"    Размер: {len(response.content)}")
    
    if 'admin' in response.text.lower() or 'bitrix' in response.text.lower():
        print("    [OK] Админка доступна")
    else:
        print("    [WARN] Странное содержимое")
else:
    print(f"    [ERROR] Статус: {response.status_code}")

# 3. Проверяем куки
print("\n[3] Куки сессии:")
for cookie in session.cookies:
    if 'BITRIX_' in cookie.name or 'PHPSESSID' in cookie.name:
        print(f"    {cookie.name}: {cookie.value[:50]}...")

# 4. Пробуем редактировать существующую
print("\n[4] Редактирование существующей...")
edit_url = f"{BITRIX_BASE}/bitrix/admin/public_file_edit.php"
params = {"site": "s1", "path": "/index.php"}

response = session.get(edit_url, params=params, timeout=30)
print(f"    Статус: {response.status_code}")

if response.status_code == 200 and len(response.content) > 1000:
    print("    [OK] Страница редактирования доступна")
    
    # Ищем форму
    soup = BeautifulSoup(response.text, 'html.parser')
    form = soup.find('form')
    if form:
        print("    [OK] Форма найдена")
    else:
        print("    [WARN] Форма не найдена")
else:
    print("    [ERROR] Страница недоступна")

print("\n[OK] Проверка завершена")
