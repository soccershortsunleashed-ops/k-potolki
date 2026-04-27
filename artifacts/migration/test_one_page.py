"""
ТЕСТОВАЯ миграция ОДНОЙ страницы
Цель: показать текст на странице в Битрикс
"""

import sys
from pathlib import Path
import requests
from bs4 import BeautifulSoup
import time

# Конфигурация
DONOR_URL = "https://k-potolki.ru/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu"
BITRIX_BASE = "https://k-potolki.intecwork1.ru"
BITRIX_USERNAME = "admin"
BITRIX_PASSWORD = "dTcyf05ghbikf"

# Прокси
PROXY_CONFIG = {
    'http': 'http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/',
    'https': 'http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/',
}


def fetch_page(url):
    """Скачивание страницы"""
    print(f"\n[1] Скачивание страницы: {url}")
    session = requests.Session()
    # session.proxies.update(PROXY_CONFIG)  # Отключено
    session.headers.update({"User-Agent": "Mozilla/5.0"})
    
    response = session.get(url, timeout=120)
    print(f"    Размер: {len(response.text)} байт")
    return response.text


def extract_content(html):
    """Извлечение ТОЛЬКО контента"""
    print("\n[2] Извлечение контента...")
    soup = BeautifulSoup(html, 'html.parser')
    
    # Основной контент - catalog-item-page (ВЕСЬ блок)
    content_div = soup.find('div', id='catalog-item-page')
    
    if not content_div:
        print("    [WARN] catalog-item-page не найден, ищем catalog-item-row")
        content_div = soup.find('div', class_='row catalog-item-row clearfix')
    
    if not content_div:
        print("    [WARN] catalog-item-row не найден, ищем art-postcontent")
        content_div = soup.find('div', class_='art-postcontent')
    
    if not content_div:
        print("    [ERROR] Контент не найден!")
        return None
    
    # Очищаем от Drupal-комментариев и мусора
    content = str(content_div)
    
    # Удаляем HTML-комментарии
    import re
    content = re.sub(r'<!--.*?-->', '', content, flags=re.DOTALL)
    
    # Удаляем <pre> блоки с отладочной информацией (Drupal debug)
    content = re.sub(r'<pre[^>]*>.*?</pre>', '', content, flags=re.DOTALL)
    
    # Удаляем THEME DEBUG текст
    content = re.sub(r'THEME DEBUG.*?<!-- END OUTPUT', '', content, flags=re.DOTALL)
    content = re.sub(r'CALL:.*?\n', '', content)
    content = re.sub(r'FILE NAME SUGGESTIONS:.*?\n', '', content)
    content = re.sub(r'BEGIN OUTPUT.*?\n', '', content)
    
    # Удаляем Drupal array() отладку
    content = re.sub(r'array\([^)]+\)\s*\{[^}]+\}', '', content, flags=re.DOTALL)
    
    # Удаляем лишние пустые строки
    content = re.sub(r'\n\s*\n\s*\n', '\n', content)
    content = content.strip()
    
    print(f"    Размер контента: {len(content)} байт")
    
    # Проверяем текст
    text_soup = BeautifulSoup(content, 'html.parser')
    text = text_soup.get_text(strip=True)
    print(f"    Текст: {len(text)} символов")
    print(f"    Первые 400 символов:\n    {'-'*60}")
    print(f"    {text[:400]}...")
    print(f"    {'-'*60}")
    
    return content


def login_to_bitrix(session):
    """Авторизация в Битрикс"""
    print("\n[3] Авторизация в Битрикс...")
    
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
        return True
    
    print("    [ERROR] Авторизация не удалась")
    return False


def upload_to_bitrix(content, title, description):
    """Загрузка в Битрикс"""
    print("\n[4] Загрузка в Битрикс...")
    
    session = requests.Session()
    session.headers.update({"User-Agent": "Mozilla/5.0"})
    
    # Авторизация
    if not login_to_bitrix(session):
        return False
    
    # Получаем sessid
    edit_url = f"{BITRIX_BASE}/bitrix/admin/public_file_edit.php"
    params = {"site": "s1", "path": "/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php"}
    
    response = session.get(edit_url, params=params, timeout=30)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Извлекаем hidden поля
    form_data = {}
    for inp in soup.find_all('input', type='hidden'):
        name = inp.get('name')
        value = inp.get('value', '')
        if name:
            form_data[name] = value
    
    # Добавляем наш контент
    form_data['CONTENT'] = content
    form_data['SAVE'] = 'Y'
    form_data['TITLE'] = title
    form_data['DESCRIPTION'] = description
    form_data['PAGE_TITLE'] = title
    form_data['NAV_CHAIN'] = title
    form_data['mode'] = 'public'
    
    # POST сохраняем
    response = session.post(edit_url, params=params, data=form_data, timeout=30)
    
    if response.status_code == 200:
        print(f"    [OK] Страница загружена!")
        print(f"    URL: {BITRIX_BASE}{params['path']}")
        return True
    
    print(f"    [ERROR] Ошибка: {response.status_code}")
    return False


def main():
    print("="*60)
    print("ТЕСТОВАЯ МИГРАЦИЯ - ОДНА СТРАНИЦА")
    print("="*60)
    
    # 1. Скачиваем
    html = fetch_page(DONOR_URL)
    
    # 2. Извлекаем контент
    content = extract_content(html)
    
    if not content:
        print("\n[ERROR] Не удалось извлечь контент!")
        return
    
    # 3. Загружаем в Битрикс
    title = "Натяжные потолки с фотопечатью заказать в Москве"
    description = "Натяжные потолки с фотопечатью по низкой цене в Москве. Каталог, фото, цены. Установка под ключ."
    
    success = upload_to_bitrix(content, title, description)
    
    # Итог
    print("\n" + "="*60)
    if success:
        print("[OK] ТЕСТ УСПЕШЕН!")
        print(f"\n[URL] Откройте страницу:")
        print(f"   {BITRIX_BASE}/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php")
        print("\n[CHECK] Проверьте:")
        print("   1. Текст отображается")
        print("   2. Изображения на месте")
        print("   3. Формы работают")
    else:
        print("[ERROR] ТЕСТ НЕ УДАЛСЯ")
    print("="*60)


if __name__ == "__main__":
    main()
