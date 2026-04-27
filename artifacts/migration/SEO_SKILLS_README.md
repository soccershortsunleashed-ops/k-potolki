# SEO Skills для миграции

Быстрый старт для сохранения SEO при миграции с Drupal на 1C-Битрикс.

---

## 📦 Что внутри

| Файл | Назначение |
|------|-----------|
| `seo_extractor.py` | Извлечение SEO-данных из HTML |
| `seo_tools.py` | Генерация редиректов, sitemap, robots.txt |
| `SKILL.md` | Документация SEO-скилла |
| `SEO_MIGRATION_GUIDE.md` | Полное руководство по SEO-миграции |

---

## 🚀 Быстрый старт

### 1. Автоматическая миграция с SEO

```bash
# SEO включено по умолчанию!
python artifacts/migration/drupal_to_bitrix_migrator.py
```

Для каждой страницы автоматически:
- ✅ Извлекаются все meta-теги
- ✅ Сохраняется structured data
- ✅ Извлекаются заголовки H1-H6
- ✅ Проверяется SEO-score
- ✅ Генерируются Bitrix-поля
- ✅ Применяются при загрузке

### 2. Ручное извлечение SEO

```python
from seo_extractor import extract_seo_from_html

html = "<html>...</html>"
url = "https://k-potolki.ru/"

seo_data = extract_seo_from_html(html, url)

print(f"SEO Score: {seo_data['validation']['score']}/100")
print(f"Title: {seo_data['meta']['title']}")
print(f"Description: {seo_data['meta']['description']}")
```

### 3. Генерация 301-редиректов

```python
from seo_tools import RedirectGenerator

redirect_gen = RedirectGenerator(
    donor_base="https://k-potolki.ru",
    bitrix_base="https://k-potolki.intecwork1.ru"
)

# Добавить редиректы
redirect_gen.add_redirect("/", "/index.php")
redirect_gen.add_redirect("/old-page", "/new-page/index.php")

# Сохранить во всех форматах
redirect_gen.save_all("artifacts/migration/seo-output/")
```

### 4. Генерация sitemap.xml

```python
from seo_tools import SitemapGenerator

sitemap_gen = SitemapGenerator("https://k-potolki.intecwork1.ru")

# Добавить из отчета миграции
sitemap_gen.add_urls_from_migration_report(
    "artifacts/migration/bitrix-ready/migration_report.json"
)

# Сгенерировать
sitemap_gen.generate_xml("artifacts/migration/seo-output/sitemap.xml")
```

### 5. Генерация robots.txt

```python
from seo_tools import RobotsGenerator

robots_gen = RobotsGenerator("https://k-potolki.intecwork1.ru")
robots_gen.generate_default("artifacts/migration/seo-output/robots.txt")
```

### 6. Проверка SEO после миграции

```python
from seo_tools import SEOMigrationChecker

checker = SEOMigrationChecker(
    "artifacts/migration/bitrix-ready/migration_report.json"
)

results = checker.check_all()
print(f"Success: {results['success_pages']}/{results['total_pages']}")
print(f"Avg SEO Score: {results['avg_seo_score']:.1f}/100")
```

---

## 📊 SEO-данные которые извлекаются

### Meta-теги
- ✅ Title
- ✅ Description
- ✅ Keywords
- ✅ Robots
- ✅ Author
- ✅ Viewport

### Open Graph
- ✅ og:title
- ✅ og:description
- ✅ og:image
- ✅ og:url
- ✅ og:type
- ✅ og:site_name

### Twitter Card
- ✅ twitter:card
- ✅ twitter:title
- ✅ twitter:description
- ✅ twitter:image

### Structured Data
- ✅ JSON-LD скрипты
- ✅ Microdata (itemscope, itemtype, itemprop)
- ✅ BreadcrumbList
- ✅ LocalBusiness
- ✅ Product
- ✅ Service

### Контент
- ✅ Заголовки H1-H6 (с порядком в документе)
- ✅ Внутренние ссылки (с anchor text)
- ✅ Изображения (src, alt, title, dimensions)
- ✅ Canonical URL
- ✅ Hreflang
- ✅ Breadcrumbs

---

## 📁 Выходные файлы

После миграции для каждой страницы:

```
artifacts/migration/bitrix-ready/[page-path]/
├── original.html              # Оригинал с Drupal
├── with_media.html            # С путями к медиа
├── cleaned.html               # Очищенный от Drupal
├── seo_data.json              # Все SEO-данные
├── bitrix_seo_fields.json     # Поля для Битрикс
└── forms.json                 # Формы (если есть)
```

### Пример seo_data.json

```json
{
  "meta": {
    "title": "Натяжные потолки в Москве",
    "description": "Установка натяжных потолков...",
    "keywords": "потолки, натяжные, Москва",
    "open_graph": {...},
    "twitter": {...},
    "robots": "index, follow"
  },
  "structured_data": [...],
  "headings": [
    {"level": 1, "text": "Натяжные потолки"},
    {"level": 2, "text": "Преимущества"}
  ],
  "images": [...],
  "canonical": "https://k-potolki.ru/",
  "validation": {
    "score": 95,
    "critical": [],
    "warnings": []
  },
  "bitrix_fields": {
    "TITLE": "...",
    "DESCRIPTION": "...",
    "KEYWORDS": "..."
  }
}
```

---

## ✅ SEO-валидация

### Критические проблемы (-10 баллов каждая)

- ❌ MISSING_TITLE - Нет title тега
- ❌ MISSING_DESCRIPTION - Нет meta description
- ❌ MISSING_H1 - Нет H1 заголовка
- ❌ MULTIPLE_H1 - Несколько H1 заголовков
- ❌ MISSING_CANONICAL - Нет canonical URL
- ❌ MISSING_ALT - Изображения без alt текста

### Предупреждения (-2 балла каждое)

- ⚠️ TITLE_TOO_SHORT - Title < 30 символов
- ⚠️ TITLE_TOO_LONG - Title > 60 символов
- ⚠️ DESCRIPTION_TOO_SHORT - Description < 120 символов
- ⚠️ DESCRIPTION_TOO_LONG - Description > 160 символов
- ⚠️ SKIPPED_HEADING - Пропуск уровня заголовка (H2 → H4)

### Бонусы (+3-5 баллов)

- ✅ +5 Structured data присутствует
- ✅ +5 Canonical URL указан
- ✅ +5 Breadcrumbs присутствуют
- ✅ +5 Все изображения имеют alt
- ✅ +3 Open Graph теги
- ✅ +3 Twitter Card теги

### Интерпретация scores

| Score | Статус | Действия |
|-------|--------|----------|
| 90-100 | Отлично | Готово к миграции |
| 70-89 | Хорошо | Исправить предупреждения |
| 50-69 | Удовлетворительно | Исправить критические проблемы |
| <50 | Плохо | Требуется полная оптимизация |

---

## 🔀 301-редиректы

### Форматы выходных файлов

1. **.htaccess** (Apache)
```apache
RewriteEngine On
RewriteRule ^old-page$ /new-page/index.php [R=301,L]
```

2. **nginx.conf** (Nginx)
```nginx
location = /old-page {
    return 301 /new-page/index.php;
}
```

3. **urlrewrite.php** (Битрикс)
```php
<?php
$arUrlRewrite = array(
    array(
        'CONDITION' => '#^/old-page#',
        'PATH' => '/new-page/index.php',
        'STATUS' => '301',
    ),
);
?>
```

4. **redirects.csv** (импорт)
```csv
old_url,new_url,redirect_type
/old-page,/new-page/index.php,301
```

### Где размещать

**Apache:**
```
Корень сайта: /.htaccess
Или: /bitrix/.htaccess
```

**Nginx:**
```
Конфиг виртуального хоста: /etc/nginx/sites-available/
```

**Битрикс:**
```
Админка → Настройки → Настройки продукта → Сайты
Или файл: /urlrewrite.php
```

---

## 🗺️ Sitemap.xml

### Приоритеты

| Тип страницы | Priority | Changefreq |
|-------------|----------|------------|
| Главная | 1.0 | daily |
| Каталог | 0.8 | weekly |
| Услуги | 0.7 | weekly |
| Страницы | 0.5 | monthly |
| Новости | 0.6 | daily |

### Пример

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://k-potolki.intecwork1.ru/index.php</loc>
    <lastmod>2025-01-15</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>
</urlset>
```

### Отправка

1. **Google:** https://search.google.com/search-console
2. **Yandex:** https://webmaster.yandex.ru

---

## 📋 Чек-лист

### До миграции
- [ ] Сделать аудит текущего сайта (Screaming Frog)
- [ ] Экспортировать все URL
- [ ] Сохранить текущие позиции (Ahrefs/Semrush)
- [ ] Сделать бэкап sitemap.xml и robots.txt

### Во время миграции
- [ ] Запустить миграцию с SEO-модулем
- [ ] Проверить SEO-score для каждой страницы (>80)
- [ ] Исправить критические проблемы
- [ ] Сохранить все structured data

### После миграции
- [ ] Сгенерировать 301-редиректы
- [ ] Разместить редиректы на сервере
- [ ] Сгенерировать новый sitemap.xml
- [ ] Сгенерировать новый robots.txt
- [ ] Отправить sitemap в Google Search Console
- [ ] Отправить sitemap в Yandex.Webmaster
- [ ] Проверить отсутствие 404 ошибок
- [ ] Мониторить позиции 30 дней

---

## 📈 Мониторинг

### Первые 7 дней

- [ ] Ежедневная проверка трафика (Analytics)
- [ ] Ежедневная проверка позиций
- [ ] Проверка индексации (GSC)
- [ ] Проверка 404 ошибок

### Первые 30 дней

- [ ] Еженедельный отчет по позициям
- [ ] Еженедельная проверка трафика
- [ ] Исправление ошибок сканирования
- [ ] Оптимизация проблемных страниц

### Целевые метрики

| Метрика | Цель | Допустимо |
|---------|------|-----------|
| Трафик | Без изменений | ±5% |
| Позиции | Без изменений | ±2 позиции |
| Индексация | 100% | ±5% |
| 404 ошибки | 0 | <10 |

---

## 📚 Документация

- [`SKILL.md`](artifacts/migration/skills/seo-site-migration/SKILL.md) - Полная спецификация SEO-скилла
- [`SEO_MIGRATION_GUIDE.md`](artifacts/migration/SEO_MIGRATION_GUIDE.md) - Подробное руководство
- [`seo_extractor.py`](artifacts/migration/seo_extractor.py) - Модуль извлечения SEO
- [`seo_tools.py`](artifacts/migration/seo_tools.py) - Инструменты (редиректы, sitemap, robots.txt)

---

**Версия:** 1.0  
**Основано на:** vercel-labs/agent-skills format + лучшие практики SEO
