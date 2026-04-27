"""
ИСПРАВЛЕНИЕ: Пути к изображениям и повторная загрузка
"""

import sys
from pathlib import Path
import re

sys.path.insert(0, str(Path(__file__).parent))

from drupal_to_bitrix_migrator import (
    DonorScraper, BitrixUploader, PageMigrator, DrupalCleaner,
    DOWNLOAD_DIR, OUTPUT_DIR, MEDIA_DIR,
    BITRIX_BASE, BITRIX_USERNAME, BITRIX_PASSWORD,
    DONOR_BASE
)
from bs4 import BeautifulSoup

# Страницы для исправления
PAGES = [
    "/po-oformleniyu/natyazhnoj-potolok-s-shumoizolyatsiej/index.php",
    "/po-oformleniyu/natyazhnoj-potolok-zvjozdnoe-nebo/index.php",
    "/po-oformleniyu/natyazhnye-potolki-s-fotopechatyu/index.php",
    "/po-oformleniyu/natyazhnye-potolki-so-svetovymi-liniyami/index.php",
    "/po-oformleniyu/paryaschie-natyazhnye-potolki/index.php",
    "/po-oformleniyu/poluprozrachnye-natyazhnye-potolki/index.php",
    "/po-oformleniyu/slot-linii/index.php",
    "/po-oformleniyu/tenevye-natyazhnye-potolki/index.php",
    "/po-oformleniyu/trekovaya-sistema/index.php",
    "/po-oformleniyu/tsvetnye-potolki/index.php",
    "/katalog/foto/index.php",
    "/katalog/idei-natyazhnogo-potolka/index.php",
    "/katalog/nashi-raboty/index.php",
    "/katalog/natyazhnye-potolki-video/index.php",
    "/katalog/sliv-vody/index.php",
]

print("="*60)
print("ИСПРАВЛЕНИЕ ПУТЕЙ К ИЗОБРАЖЕНИЯМ")
print("="*60)

# Инициализация
print("\n[INIT] Инициализация...")
uploader = BitrixUploader(BITRIX_BASE, BITRIX_USERNAME, BITRIX_PASSWORD)

if not uploader.login():
    print("[ERROR] Авторизация не удалась")
    sys.exit(1)

cleaner = DrupalCleaner()

# Обработка каждой страницы
for i, page_path in enumerate(PAGES, 1):
    print(f"\n[{i}/{len(PAGES)}] {page_path}")
    
    # Находим папку с файлами
    dir_name = page_path.replace('/index.php', '').strip('/')
    page_dir = OUTPUT_DIR / dir_name
    
    if not page_dir.exists():
        print(f"  [WARN] Папка не найдена: {page_dir}")
        continue
    
    cleaned_file = page_dir / "index" / "cleaned.html"
    if not cleaned_file.exists():
        print(f"  [WARN] Файл не найден: {cleaned_file}")
        continue
    
    # Читаем контент
    content = cleaned_file.read_text(encoding='utf-8')
    soup = BeautifulSoup(content, 'html.parser')
    
    # Исправляем пути к изображениям
    img_count = 0
    for img in soup.find_all(['img', 'a', 'video', 'source']):
        for attr in ['src', 'href']:
            if img.has_attr(attr):
                url = img[attr]
                # Исправляем /upload/migration/images/ -> /upload/images/migration/
                if '/upload/migration/' in url:
                    # Извлекаем тип файла и имя
                    parts = url.split('/upload/migration/')
                    if len(parts) == 2:
                        file_type = parts[1].split('/')[0]  # images, videos, css, js
                        file_name = '/'.join(parts[1].split('/')[1:])
                        new_url = f"/upload/{file_type}/migration/{file_name}"
                        img[attr] = new_url
                        img_count += 1
    
    # Сохраняем исправленный контент
    fixed_content = str(soup)
    cleaned_file.write_text(fixed_content, encoding='utf-8')
    print(f"  [OK] Исправлено путей: {img_count}")
    
    # Извлекаем заголовок
    h1 = soup.find('h1')
    title = h1.get_text().strip() if h1 else "Без заголовка"
    
    # Загружаем в Битрикс
    print(f"  [UPLOAD] Загрузка в Битрикс...")
    success = uploader.upload_page(
        page_path,
        fixed_content,
        title
    )
    
    if success:
        print(f"  [OK] Страница загружена: {BITRIX_BASE}{page_path}")
    else:
        print(f"  [ERROR] Ошибка загрузки: {page_path}")

print("\n" + "="*60)
print("ГОТОВО!")
print("="*60)
