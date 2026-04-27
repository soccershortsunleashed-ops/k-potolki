# SEO Migration Guide
## Полное руководство по сохранению SEO при миграции с Drupal на 1C-Битрикс

---

## 📋 Содержание

1. [Обзор](#обзор)
2. [SEO-элементы для переноса](#seo-элементы-для-переноса)
3. [Использование SEO-модуля](#использование-seo-модуля)
4. [301-редиректы](#301-редиректы)
5. [Sitemap и Robots.txt](#sitemap-и-robotstxt)
6. [Проверка после миграции](#проверка-после-миграции)
7. [Чек-лист](#чек-лист)

---

## 🎯 Обзор

**Цель:** Перенести 100% SEO-веса с сайта на Drupal на сайт на 1C-Битрикс без потерь.

**Критические элементы:**
- ✅ Meta-теги (title, description, keywords)
- ✅ Structured data (JSON-LD, Microdata)
- ✅ Заголовки (H1-H6)
- ✅ Внутренние ссылки
- ✅ Image SEO (alt, title, dimensions)
- ✅ Canonical URLs
- ✅ Robots meta
- ✅ Hreflang (для многоязычных сайтов)
- ✅ Breadcrumbs
- ✅ Open Graph и Twitter Cards

---

## 📦 SEO-элементы для переноса

### 1. Meta-теги

```html
<!-- Title (50-60 символов) -->
<title>Натяжные потолки в Москве - цена с установкой</title>

<!-- Description (120-160 символов) -->
<meta name="description" content="Натяжные потолки от производителя...">

<!-- Keywords (опционально) -->
<meta name="keywords" content="натяжные потолки, установка, Москва">

<!-- Robots -->
<meta name="robots" content="index, follow">
```

### 2. Open Graph

```html
<meta property="og:title" content="Натяжные потолки">
<meta property="og:description" content="Лучшие цены в Москве">
<meta property="og:image" content="https://.../image.jpg">
<meta property="og:url" content="https://k-potolki.ru/">
<meta property="og:type" content="website">
```

### 3. Twitter Card

```html
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Натяжные потолки">
<meta name="twitter:description" content="Лучшие цены">
<meta name="twitter:image" content="https://.../image.jpg">
```

### 4. Structured Data (JSON-LD)

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "K-Потолки",
  "url": "https://k-potolki.ru",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Москва",
    "addressCountry": "RU"
  },
  "telephone": "+7-495-XXX-XX-XX"
}
</script>
```

### 5. Canonical

```html
<link rel="canonical" href="https://k-potolki.ru/" />
```

### 6. Hreflang (если есть языковые версии)

```html
<link rel="alternate" hreflang="ru" href="https://k-potolki.ru/" />
<link rel="alternate" hreflang="en" href="https://k-potolki.ru/en/" />
```

---

## 🚀 Использование SEO-модуля

### Базовое использование

```python
from seo_extractor import extract_seo_from_html

# Извлечь SEO-данные из HTML
seo_data = extract_seo_from_html(html_content, page_url)

# Получить оценку SEO
print(f"SEO Score: {seo_data['validation']['score']}/100")

# Получить критические проблемы
for issue in seo_data['validation']['critical']:
    print(f"CRITICAL: {issue}")

# Получить предупреждения
for warning in seo_data['validation']['warnings']:
    print(f"WARNING: {warning}")

# Получить Bitrix-поля
bitrix_fields = seo_data['bitrix_fields']
print(f"TITLE: {bitrix_fields['TITLE']}")
print(f"DESCRIPTION: {bitrix_fields['DESCRIPTION']}")
```

### В составе миграции

```python
# В drupal_to_bitrix_migrator.py SEO включен по умолчанию!

python drupal_to_bitrix_migrator.py

# Для каждой страницы:
# 1. Извлекаются SEO-данные
# 2. Проверяется SEO-score
# 3. Генерируются Bitrix-поля
# 4. Поля применяются при загрузке страницы
```

### Структура выходных данных

После миграции для каждой страницы создаются файлы:

```
artifacts/migration/bitrix-ready/[page-path]/
├── original.html           # Оригинал с Drupal
├── cleaned.html            # Очищенный HTML
├── seo_data.json           # Все SEO-данные
├── bitrix_seo_fields.json  # Поля для Битрикс
└── forms.json              # Данные форм (если есть)
```

### Пример seo_data.json

```json
{
  "meta": {
    "title": "Натяжные потолки в Москве",
    "description": "Установка натяжных потолков...",
    "keywords": "потолки, натяжные, Москва",
    "open_graph": {
      "og:title": "...",
      "og:description": "..."
    },
    "twitter": {...},
    "robots": "index, follow"
  },
  "structured_data": [...],
  "headings": [
    {"level": 1, "text": "Натяжные потолки"},
    {"level": 2, "text": "Преимущества"}
  ],
  "images": [
    {"src": "...", "alt": "...", "title": "..."}
  ],
  "canonical": "https://k-potolki.ru/",
  "breadcrumbs": [...],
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

## 🔀 301-редиректы

### Почему это важно

301-редиректы сообщают поисковым системам, что страница переместилась навсегда. Это сохраняет:
- Поисковые Rankings
- Link equity (вес ссылок)
- Пользовательский опыт

### Генерация редиректов

```python
from seo_tools import RedirectGenerator

# Создать генератор
redirect_gen = RedirectGenerator(
    donor_base="https://k-potolki.ru",
    bitrix_base="https://k-potolki.intecwork1.ru"
)

# Добавить редиректы
redirect_gen.add_redirect("/", "/index.php")
redirect_gen.add_redirect("/about", "/about/index.php")
redirect_gen.add_redirect("/services/ceiling", "/services/natyazhnye-potolki/index.php")

# Сохранить во всех форматах
redirect_gen.save_all("artifacts/migration/seo-output/redirects/")
```

### Выходные файлы

Создаются 4 формата:

1. **redirects.htaccess** (Apache)
```apache
RewriteEngine On
RewriteRule ^about$ /about/index.php [R=301,L]
```

2. **redirects.nginx** (Nginx)
```nginx
location = /about {
    return 301 /about/index.php;
}
```

3. **urlrewrite.php** (Битрикс)
```php
<?php
$arUrlRewrite = array(
    array(
        'CONDITION' => '#^/about#',
        'PATH' => '/about/index.php',
        'STATUS' => '301',
    ),
);
?>
```

4. **redirects.csv** (для импорта)
```csv
old_url,new_url,redirect_type
/about,/about/index.php,301
```

### Размещение в Битрикс

**Вариант 1: Через .htaccess** (если Apache)
```
Разместить в корне сайта: /bitrix/.htaccess
```

**Вариант 2: Через Битрикс**
1. Админка → Настройки → Настройки продукта → Сайты → Список сайтов
2. Редактировать сайт → вкладка "Дополнительно"
3. Или использовать urlrewrite.php

**Вариант 3: Через Nginx**
```
Добавить в конфиг виртуального хоста
```

---

## 🗺️ Sitemap и Robots.txt

### Генерация sitemap.xml

```python
from seo_tools import SitemapGenerator

# Создать генератор
sitemap_gen = SitemapGenerator("https://k-potolki.intecwork1.ru")

# Добавить URL из отчета миграции
sitemap_gen.add_urls_from_migration_report(
    "artifacts/migration/bitrix-ready/migration_report.json"
)

# Сгенерировать XML
sitemap_gen.generate_xml("artifacts/migration/seo-output/sitemap.xml")

# Или простой TXT список
sitemap_gen.generate_txt("artifacts/migration/seo-output/sitemap.txt")
```

### Пример sitemap.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://k-potolki.intecwork1.ru/index.php</loc>
    <lastmod>2025-01-15</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://k-potolki.intecwork1.ru/about/index.php</loc>
    <lastmod>2025-01-15</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.5</priority>
  </url>
</urlset>
```

### Генерация robots.txt

```python
from seo_tools import RobotsGenerator

# Создать генератор
robots_gen = RobotsGenerator("https://k-potolki.intecwork1.ru")

# Сгенерировать стандартный для Битрикс
robots_gen.generate_default("artifacts/migration/seo-output/robots.txt")
```

### Пример robots.txt

```txt
# robots.txt for https://k-potolki.intecwork1.ru
# Generated: 2025-01-15

User-agent: *
Allow: /
Disallow: /bitrix/
Disallow: /upload/
Disallow: /local/
Disallow: /auth/
Disallow: /personal/
Disallow: /admin/
Disallow: /*?print=
Disallow: *&print=

User-agent: Yandex
Allow: /
Disallow: /bitrix/
Disallow: /upload/

Sitemap: https://k-potolki.intecwork1.ru/sitemap.xml
```

### Размещение

1. **sitemap.xml** → корень сайта: `/sitemap.xml`
2. **robots.txt** → корень сайта: `/robots.txt`

После размещения:
1. Отправить sitemap в [Google Search Console](https://search.google.com/search-console)
2. Отправить sitemap в [Yandex.Webmaster](https://webmaster.yandex.ru)

---

## ✅ Проверка после миграции

### Автоматическая проверка

```python
from seo_tools import SEOMigrationChecker

# Проверить миграцию
checker = SEOMigrationChecker(
    "artifacts/migration/bitrix-ready/migration_report.json"
)

# Получить результаты
results = checker.check_all()

print(f"Pages: {results['success_pages']}/{results['total_pages']}")
print(f"Average SEO Score: {results['avg_seo_score']:.1f}/100")
print(f"Issues: {len(results['issues'])}")

# Сгенерировать отчет
checker.generate_report("artifacts/migration/seo-output/seo_report.txt")
```

### Ручная проверка

#### 1. Google Search Console

- [ ] Проверить индексацию страниц
- [ ] Проверить Coverage Report (ошибки 404)
- [ ] Проверить Enhanced Results (structured data)
- [ ] Отправить новый sitemap

#### 2. Yandex.Webmaster

- [ ] Проверить индексацию
- [ ] Проверить ошибки сканирования
- [ ] Проверить structured data
- [ ] Отправить новый sitemap

#### 3. Rich Results Test

Проверить structured data:
- [ ] https://search.google.com/test/rich-results

#### 4. PageSpeed Insights

Проверить скорость загрузки:
- [ ] https://pagespeed.web.dev/

#### 5. Проверка редиректов

```bash
# Проверить 301-редирект
curl -I https://k-potolki.ru/old-page
# Должен вернуть: HTTP/1.1 301 Moved Permanently
# Location: https://k-potolki.intecwork1.ru/new-page
```

#### 6. Проверка мета-тегов

Открыть страницу → View Source → Проверить:
- [ ] Title (50-60 символов)
- [ ] Description (120-160 символов)
- [ ] Canonical URL
- [ ] Robots meta
- [ ] Open Graph tags
- [ ] Structured data (JSON-LD)

---

## 📋 Чек-лист SEO-миграции

### Pre-Migration (До миграции)

- [ ] **Аудит текущего сайта**
  - [ ] Crawl сайта (Screaming Frog / Sitebulb)
  - [ ] Экспорт всех URL
  - [ ] Экспорт title/description всех страниц
  - [ ] Экспорт structured data
  - [ ] Скриншоты текущих позиций (Ahrefs/Semrush)

- [ ] **Бэкап**
  - [ ] sitemap.xml
  - [ ] robots.txt
  - [ ] .htaccess (существующие редиректы)
  - [ ] База данных Drupal

- [ ] **Планирование**
  - [ ] Маппинг URL (старые → новые)
  - [ ] Список 301-редиректов
  - [ ] План миграции по страницам

### During Migration (Во время миграции)

- [ ] **Для каждой страницы:**
  - [ ] Извлечь SEO-данные (title, description, keywords)
  - [ ] Извлечь structured data (JSON-LD)
  - [ ] Извлечь headings (H1-H6)
  - [ ] Извлечь canonical URL
  - [ ] Извлечь meta robots
  - [ ] Извлечь hreflang (если есть)
  - [ ] Извлечь breadcrumbs
  - [ ] Извлечь Open Graph
  - [ ] Извлечь Twitter Card
  - [ ] Извлечь image alt attributes
  - [ ] Проверить SEO-score (цель: >80/100)
  - [ ] Применить SEO-поля в Битрикс

- [ ] **Медиафайлы:**
  - [ ] Скачать все изображения
  - [ ] Сохранить alt и title атрибуты
  - [ ] Загрузить в /upload/ Битрикс
  - [ ] Обновить пути в HTML

- [ ] **Внутренние ссылки:**
  - [ ] Проверить работу всех ссылок
  - [ ] Обновить пути на новые URL
  - [ ] Проверить nofollow атрибуты

### Post-Migration (После миграции)

- [ ] **Техническая проверка:**
  - [ ] Сгенерировать 301-редиректы
  - [ ] Разместить редиректы на сервере
  - [ ] Сгенерировать новый sitemap.xml
  - [ ] Сгенерировать новый robots.txt
  - [ ] Разместить в корне сайта

- [ ] **Проверка редиректов:**
  - [ ] Протестировать все 301-редиректы
  - [ ] Проверить цепочки редиректов (не должно быть)
  - [ ] Проверить отсутствие 404 ошибок

- [ ] **Google Search Console:**
  - [ ] Добавить новый сайт (если домен изменился)
  - [ ] Отправить новый sitemap
  - [ ] Проверить Coverage Report
  - [ ] Проверить Enhanced Results

- [ ] **Yandex.Webmaster:**
  - [ ] Добавить новый сайт
  - [ ] Отправить sitemap
  - [ ] Проверить ошибки сканирования

- [ ] **Аналитика:**
  - [ ] Проверить Google Analytics (код на месте)
  - [ ] Проверить Yandex.Metrica (код на месте)
  - [ ] Настроить цели/конверсии
  - [ ] Проверить e-commerce (если есть)

- [ ] **Мониторинг (30 дней):**
  - [ ] Ежедневная проверка позиций
  - [ ] Ежедневная проверка трафика
  - [ ] Еженедельная проверка индексации
  - [ ] Исправление ошибок

---

## 📊 Метрики успеха

### Ожидаемые результаты (через 30 дней)

| Метрика | Цель | Допустимое отклонение |
|---------|------|----------------------|
| Органический трафик | Без изменений | ±5% |
| Позиции ключевых слов | Без изменений | ±2 позиции |
| Индексированные страницы | Без изменений | ±5% |
| CTR в поиске | Без изменений | ±10% |
| Скорость загрузки | Улучшение | -10% |

### Тревожные сигналы

🚨 **Требуют немедленного вмешательства:**

- Падение трафика >20%
- Потеря >10 позиций по ключевым запросам
- Массовые 404 ошибки
- Выпадение из индекса >10% страниц
- Падение скорости загрузки >30%

---

## 🛠️ Инструменты

### Рекомендуемые

1. **Screaming Frog** - Crawling сайта
2. **Sitebulb** - Аудит SEO
3. **Ahrefs/Semrush** - Мониторинг позиций
4. **Google Search Console** - Индексация
5. **Yandex.Webmaster** - Индексация в Яндексе
6. **PageSpeed Insights** - Скорость загрузки
7. **Rich Results Test** - Structured data

### Встроенные в скрипт

- `seo_extractor.py` - Извлечение SEO-данных
- `seo_tools.py` - Генерация редиректов, sitemap, robots.txt
- `drupal_to_bitrix_migrator.py` - Автоматическая миграция с SEO

---

## 📞 Поддержка

При возникновении проблем:

1. Проверьте `seo_data.json` для проблемной страницы
2. Проверьте `migration_report.json` для общей статистики
3. Запустите `SEOMigrationChecker` для выявления проблем
4. Проверьте Search Console на ошибки

---

**Версия:** 1.0  
**Дата:** Январь 2025  
**На основе:** vercel-labs/agent-skills + лучшие практики SEO-миграции
