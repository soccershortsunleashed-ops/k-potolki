"""
ЗАГРУЗКА с правильной кодировкой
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
print("ЗАГРУЗКА С UTF-8 КОДИРОВКОЙ")
print("="*60)

# Читаем контент
content = CLEANED_FILE.read_text(encoding='utf-8')
print(f"\n[1] Контент: {len(content)} байт")

# Авторизация
print("\n[2] Авторизация...")
session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8",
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
print(f"    URL после входа: {response.url}")

# Получаем форму редактирования
print("\n[3] Получение формы...")
edit_url = f"{BITRIX_BASE}/bitrix/admin/public_file_edit.php"
params = {"site": "s1", "path": BITRIX_PATH}

response = session.get(edit_url, params=params, timeout=30)
soup = BeautifulSoup(response.text, 'html.parser')

# Извлекаем все hidden поля
form_data = {}
for inp in soup.find_all('input', type='hidden'):
    name = inp.get('name')
    value = inp.get('value', '')
    if name:
        form_data[name] = value

print(f"    Полей формы: {len(form_data)}")

# Добавляем наш контент - ВАЖНО: используем то же имя поля что в форме
# В Битрикс это обычно 'CONTENT' или 'fCONTENT'
content_field = 'CONTENT'
form_data[content_field] = content.encode('utf-8')  # Кодируем в UTF-8 байты
form_data['SAVE'] = 'Y'
form_data['mode'] = 'public'

# Также добавляем заголовки
title = "Натяжные потолки с фотопечатью"
form_data['TITLE'] = title.encode('utf-8')
form_data['PAGE_TITLE'] = title.encode('utf-8')
form_data['DESCRIPTION'] = "Описание".encode('utf-8')

print(f"    Поле контента: {content_field}")
print(f"    Размер контента: {len(content)} байт")

# Сохраняем
print("\n[4] Сохранение...")
response = session.post(edit_url, params=params, data=form_data, timeout=30)

print(f"    Статус: {response.status_code}")
print(f"    Размер ответа: {len(response.content)} байт")

# Проверяем успешность
if b"ok" in response.content.lower() or b"success" in response.content.lower() or response.status_code == 200:
    print("\n[OK] Завершено!")
    print(f"\nПРОВЕРЬТЕ: {BITRIX_BASE}{BITRIX_PATH}")
else:
    print("\n[WARN] Проверьте ответ")
    # Сохраняем ответ
    with open("upload_response.html", "wb") as f:
        f.write(response.content)
    print("    Сохранено: upload_response.html")

# Проверяем страницу
print("\n[5] Проверка...")
check_response = session.get(f"{BITRIX_BASE}{BITRIX_PATH}", timeout=30)
if "Стать яркой деталью" in check_response.text:
    print("    [OK] Текст найден на странице!")
else:
    print("    [ERROR] Текст НЕ найден на странице")
    print(f"    Размер страницы: {len(check_response.text)} байт")
