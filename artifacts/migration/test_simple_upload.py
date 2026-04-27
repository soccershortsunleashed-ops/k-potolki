"""
Простой тест: загружаем МИНИМАЛЬНЫЙ контент
"""

import requests
from bs4 import BeautifulSoup

BITRIX_BASE = "https://k-potolki.intecwork1.ru"
BITRIX_USERNAME = "admin"
BITRIX_PASSWORD = "dTcyf05ghbikf"

# Простой тестовый контент
TEST_CONTENT = """
<h1>ТЕСТОВЫЙ ЗАГОЛОВОК</h1>
<p>Это тестовый текст который должен появиться на странице.</p>
<p>Если вы видите этот текст - значит загрузка работает!</p>
"""

BITRIX_PATH = "/test-page-text/index.php"

print("="*60)
print("ТЕСТ: Загрузка простого текста")
print("="*60)

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})

# 1. Создаем тестовую страницу
print("\n[1] Создание страницы...")
edit_url = f"{BITRIX_BASE}/bitrix/admin/public_file_edit.php"
params = {"site": "s1", "path": BITRIX_PATH}

# GET для создания
response = session.get(edit_url, params=params, timeout=30)
soup = BeautifulSoup(response.text, 'html.parser')

# Hidden поля
form_data = {}
for inp in soup.find_all('input', type='hidden'):
    name = inp.get('name')
    value = inp.get('value', '')
    if name:
        form_data[name] = value

print(f"    Поля: {len(form_data)}")

# Добавляем контент
form_data['CONTENT'] = TEST_CONTENT
form_data['SAVE'] = 'Y'
form_data['mode'] = 'public'
form_data['TITLE'] = 'Тестовая страница'
form_data['PAGE_TITLE'] = 'Тестовая страница'

# POST
response = session.post(edit_url, params=params, data=form_data, timeout=30)
print(f"    Ответ: {len(response.content)} байт")

# 2. Проверяем
print("\n[2] Проверка...")
test_url = f"{BITRIX_BASE}{BITRIX_PATH}"
check_response = session.get(test_url, timeout=30)

if "Тестовый текст" in check_response.text:
    print("    [OK] Текст найден!")
    print(f"\n✅ УСПЕХ! Ссылка: {test_url}")
else:
    print("    [ERROR] Текст НЕ найден")
    print(f"    Размер: {len(check_response.text)}")
    
    # Что есть?
    check_soup = BeautifulSoup(check_response.text, 'html.parser')
    h1 = check_soup.find('h1')
    if h1:
        print(f"    H1: {h1.get_text(strip=True)}")
    else:
        print("    H1: не найден")
