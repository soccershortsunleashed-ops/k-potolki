"""
Сравнение страниц донора и целевого сайта
Поиск отсутствующих страниц для миграции
С использованием прокси
"""

import csv
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import time
from typing import List, Dict, Set

# Прокси для проекта
PROXY_CONFIG = {
    'http': 'http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/',
    'https': 'http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/',
}

# Настройка сессии с прокси
def create_session_with_proxy():
    """Создание сессии с прокси"""
    session = requests.Session()
    session.proxies.update(PROXY_CONFIG)
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    })
    return session


def read_donor_urls_from_csv(csv_path: str) -> List[Dict]:
    """Чтение URL донора из CSV файла"""
    urls = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            urls.append({
                'donor_url': row.get('old_url', ''),
                'bitrix_url': row.get('new_url', ''),
                'status': row.get('migration_status', ''),
                'priority': row.get('priority', ''),
            })
    return urls


def check_url_exists(url: str, session: requests.Session, timeout: int = 10) -> bool:
    """Проверка существования URL"""
    try:
        response = session.get(url, timeout=timeout, allow_redirects=True)
        return response.status_code == 200
    except Exception as e:
        print(f"    [WARN] Ошибка проверки {url}: {e}")
        return False


def get_bitrix_structure(base_url: str, session: requests.Session, timeout: int = 10) -> Set[str]:
    """Получение структуры сайта Битрикс через sitemap"""
    urls = set()
    
    # Пробуем найти sitemap
    sitemap_urls = [
        f"{base_url}/sitemap.xml",
        f"{base_url}/sitemap/index.xml",
    ]
    
    for sitemap_url in sitemap_urls:
        try:
            response = session.get(sitemap_url, timeout=timeout)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'xml')
                for loc in soup.find_all('loc'):
                    urls.add(loc.text)
                print(f"[OK] Sitemap найден: {sitemap_url} ({len(urls)} URL)")
                break
        except Exception as e:
            print(f"    [WARN] Ошибка sitemap {sitemap_url}: {e}")
            continue
    
    # Если sitemap не найден, пробуем сканирование
    if not urls:
        print("[WARN] Sitemap не найден, используем базовую структуру")
        # Добавляем основные разделы
        main_sections = [
            '/', '/kontakty', '/natyazhnye-potolki-tseny',
            '/gotovye-resheniya', '/po-materialu', '/po-oformleniyu',
            '/katalog', '/o-kompanii', '/proizvoditeli'
        ]
        for section in main_sections:
            urls.add(f"{base_url}{section}")
    
    return urls


def compare_sites(donor_urls: List[Dict], bitrix_base: str, session: requests.Session) -> Dict:
    """Сравнение сайтов"""
    results = {
        'total_donor_urls': len(donor_urls),
        'existing_on_bitrix': [],
        'missing_on_bitrix': [],
        'errors': [],
    }
    
    print(f"\n[INFO] Проверка {len(donor_urls)} страниц (с прокси)...")
    
    for i, page in enumerate(donor_urls, 1):
        donor_url = page['donor_url']
        bitrix_url = page['bitrix_url']
        
        if not bitrix_url:
            results['errors'].append({
                'donor_url': donor_url,
                'error': 'Нет URL для Битрикс'
            })
            continue
        
        # Проверяем существование на Битрикс
        exists = check_url_exists(bitrix_url, session)
        
        page_info = {
            'donor_url': donor_url,
            'bitrix_url': bitrix_url,
            'priority': page.get('priority', ''),
            'status': page.get('status', ''),
        }
        
        if exists:
            results['existing_on_bitrix'].append(page_info)
            print(f"[{i}/{len(donor_urls)}] [OK] {bitrix_url}")
        else:
            results['missing_on_bitrix'].append(page_info)
            print(f"[{i}/{len(donor_urls)}] [MISSING] {bitrix_url}")
        
        # Пауза чтобы не перегружать
        time.sleep(0.2)
    
    return results


def save_missing_pages(missing: List[Dict], output_path: str):
    """Сохранение отсутствующих страниц"""
    with open(output_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['donor_url', 'bitrix_url', 'priority', 'status'])
        writer.writeheader()
        writer.writerows(missing)
    
    print(f"\n[OK] Сохранено {len(missing)} отсутствующих страниц: {output_path}")


def main():
    # Настройка кодировки для Windows
    import sys
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    
    # Пути
    csv_path = r"C:\Users\konst\Проекты\site_audit\Потолки\artifacts\url-migration-registry.csv"
    bitrix_base = "https://k-potolki.intecwork1.ru"
    output_path = r"C:\Users\konst\Проекты\site_audit\Потолки\artifacts\missing-pages.csv"
    
    print("="*60)
    print("СРАВНЕНИЕ СТРАНИЦ ДОНОРА И БИТРИКС")
    print("="*60)
    
    # Создание сессии с прокси
    print("\n[PROXY] Настройка прокси...")
    session = create_session_with_proxy()
    print(f"    Прокси: {PROXY_CONFIG['https']}")
    
    # Чтение URL из CSV
    print("\n[1] Чтение CSV файла...")
    donor_urls = read_donor_urls_from_csv(csv_path)
    print(f"    Найдено URL: {len(donor_urls)}")
    
    # Проверка структуры Битрикс
    print("\n[2] Проверка структуры Битрикс...")
    bitrix_urls = get_bitrix_structure(bitrix_base, session)
    print(f"    URL в Битрикс: {len(bitrix_urls)}")
    
    # Сравнение
    print("\n[3] Сравнение сайтов...")
    results = compare_sites(donor_urls, bitrix_base, session)
    
    # Статистика
    print("\n" + "="*60)
    print("СТАТИСТИКА")
    print("="*60)
    print(f"Всего страниц донора: {results['total_donor_urls']}")
    print(f"Существует на Битрикс: {len(results['existing_on_bitrix'])}")
    print(f"Отсутствует на Битрикс: {len(results['missing_on_bitrix'])}")
    print(f"Ошибки: {len(results['errors'])}")
    
    # Сохранение отсутствующих
    if results['missing_on_bitrix']:
        save_missing_pages(results['missing_on_bitrix'], output_path)
        
        # Приоритеты
        p1_missing = [p for p in results['missing_on_bitrix'] if p['priority'] == 'P1']
        p2_missing = [p for p in results['missing_on_bitrix'] if p['priority'] == 'P2']
        p3_missing = [p for p in results['missing_on_bitrix'] if p['priority'] == 'P3']
        
        print(f"\nПо приоритетам:")
        print(f"  P1 (высокий): {len(p1_missing)}")
        print(f"  P2 (средний): {len(p2_missing)}")
        print(f"  P3 (низкий): {len(p3_missing)}")
        
        # Первые 15 для миграции
        print(f"\n[INFO] Первые 15 страниц для миграции:")
        for i, page in enumerate(results['missing_on_bitrix'][:15], 1):
            print(f"  {i}. {page['bitrix_url']}")
    else:
        print("\n[OK] Все страницы присутствуют на Битрикс!")
    
    print("\n" + "="*60)


if __name__ == "__main__":
    main()
