"""
ПРОВЕРКА: что реально на странице Битрикс
"""

import requests
from bs4 import BeautifulSoup

BITRIX_URL = "https://k-potolki.intecwork1.ru/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php"

print("="*60)
print("ПРОВЕРКА СТРАНИЦЫ НА БИТРИКСЕ")
print("="*60)

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})

try:
    response = session.get(BITRIX_URL, timeout=30)
    print(f"\n[OK] Страница загружена: {response.status_code}")
    print(f"    Размер: {len(response.text)} байт")
    
    html = response.text
    
    # Ищем текст
    if "Стать яркой деталью" in html:
        print("\n[OK] Текст НАЙДЕН на странице!")
        
        # Извлекаем основной контент
        soup = BeautifulSoup(html, 'html.parser')
        
        # Ищем контент
        content_div = soup.find('div', id='catalog-item-page')
        if content_div:
            text = content_div.get_text(strip=True)
            print(f"    catalog-item-page: {len(text)} символов")
        else:
            print("    [WARN] catalog-item-page не найден")
            # Пробуем найти body
            body = soup.find('body')
            if body:
                text = body.get_text(strip=True)
                print(f"    body: {len(text)} символов")
        
        # Показываем первые 500 символов
        print("\n" + "="*60)
        print("ПЕРВЫЕ 500 СИМВОЛОВ:")
        print("="*60)
        if content_div:
            print(content_div.get_text(strip=True)[:500])
        else:
            print(text[:500])
        print("="*60)
        
    else:
        print("\n[ERROR] Текст НЕ найден на странице!")
        print("\nЧто найдено:")
        
        soup = BeautifulSoup(html, 'html.parser')
        
        # Проверяем title
        title = soup.find('title')
        if title:
            print(f"    Title: {title.get_text(strip=True)}")
        
        # Проверяем h1
        h1 = soup.find('h1')
        if h1:
            print(f"    H1: {h1.get_text(strip=True)}")
        else:
            print("    H1: НЕ НАЙДЕН")
        
        # Проверяем есть ли вообще текст
        body = soup.find('body')
        if body:
            text = body.get_text(strip=True)
            print(f"    Весь текст страницы: {len(text)} символов")
        
        # Сохраняем HTML для анализа
        with open("bitrix_page_check.html", "w", encoding="utf-8") as f:
            f.write(html)
        print(f"\n[SAVE] HTML сохранен: bitrix_page_check.html")
        
except Exception as e:
    print(f"\n[ERROR] {e}")
