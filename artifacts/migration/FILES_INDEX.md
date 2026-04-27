# Файлы проекта миграции

## 📦 Полная структура

```
artifacts/migration/
│
├── drupal_to_bitrix_migrator.py    # 🔥 ГЛАВНЫЙ СКРИПТ миграции
├── seo_extractor.py                 # 🎯 Извлечение SEO-данных
├── seo_tools.py                     # 🛠️ Инструменты (редиректы, sitemap, robots.txt)
│
├── skills/
│   └── seo-site-migration/
│       └── SKILL.md                 # 📋 Спецификация SEO-скилла
│
├── README.md                        # 📖 Общая документация
├── INSTRUCTION.md                   # 📝 Пошаговая инструкция
├── SEO_MIGRATION_GUIDE.md           # 🎓 Полное руководство по SEO
├── SEO_SKILLS_README.md             # ⚡ Быстрый старт SEO
├── FILES_INDEX.md                   # 📁 Этот файл
│
└── bitrix-ready/                    # 📤 Результаты миграции
    ├── [page-path]/
    │   ├── original.html            # Оригинал с Drupal
    │   ├── with_media.html          # С путями к медиа
    │   ├── cleaned.html             # Очищенный от Drupal
    │   ├── seo_data.json            # Все SEO-данные
    │   ├── bitrix_seo_fields.json   # Поля для Битрикс
    │   └── forms.json               # Формы (если есть)
    │
    └── migration_report.json        # 📊 Отчет о миграции
```

---

## 🚀 Основные скрипты

### 1. `drupal_to_bitrix_migrator.py`

**Назначение:** Автоматическая миграция страниц с Drupal на 1C-Битрикс

**Возможности:**
- ✅ Скачивание HTML страниц
- ✅ Загрузка медиафайлов (изображения, CSS, JS, видео)
- ✅ Очистка от Drupal-артефактов
- ✅ **SEO-оптимизация** (извлечение meta-тегов, structured data)
- ✅ Загрузка страниц в Битрикс через API
- ✅ Сохранение форм и калькуляторов
- ✅ Генерация отчетов

**Использование:**
```bash
python artifacts/migration/drupal_to_bitrix_migrator.py
```

**Зависимости:**
```bash
pip install requests beautifulsoup4
```

---

### 2. `seo_extractor.py`

**Назначение:** Извлечение SEO-данных из HTML

**Классы:**
- `SEOExtractor` - Извлечение всех SEO-элементов
- `SEOValidator` - Валидация и оценка SEO
- `BitrixSEOGenerator` - Генерация полей для Битрикс

**Использование:**
```python
from seo_extractor import extract_seo_from_html

seo_data = extract_seo_from_html(html, url)
print(f"SEO Score: {seo_data['validation']['score']}/100")
```

**Извлекаемые данные:**
- Meta-теги (title, description, keywords, robots)
- Open Graph (og:title, og:description, og:image)
- Twitter Card (twitter:card, twitter:title)
- Structured Data (JSON-LD, Microdata)
- Headings (H1-H6 с порядком)
- Internal Links (с anchor text)
- Images (src, alt, title, dimensions)
- Canonical URL
- Hreflang
- Breadcrumbs

---

### 3. `seo_tools.py`

**Назначение:** SEO-инструменты для миграции

**Классы:**

#### `RedirectGenerator`
Генерация 301-редиректов

```python
from seo_tools import RedirectGenerator

gen = RedirectGenerator(donor_base, bitrix_base)
gen.add_redirect("/old", "/new")
gen.save_all("output/")
```

**Форматы:**
- `.htaccess` (Apache)
- `.nginx` (Nginx)
- `urlrewrite.php` (Битрикс)
- `.csv` (импорт)
- `.json` (отчет)

#### `SitemapGenerator`
Генерация sitemap.xml

```python
from seo_tools import SitemapGenerator

gen = SitemapGenerator(base_url)
gen.add_urls_from_migration_report("report.json")
gen.generate_xml("sitemap.xml")
```

#### `RobotsGenerator`
Генерация robots.txt

```python
from seo_tools import RobotsGenerator

gen = RobotsGenerator(base_url)
gen.generate_default("robots.txt")
```

#### `SEOMigrationChecker`
Проверка качества миграции

```python
from seo_tools import SEOMigrationChecker

checker = SEOMigrationChecker("report.json")
results = checker.check_all()
print(f"Avg SEO Score: {results['avg_seo_score']}")
```

---

## 📚 Документация

### 1. `README.md`

**Назначение:** Общая документация проекта

**Содержание:**
- Описание проекта
- Требования
- Конфигурация
- Использование
- Структура выходных данных
- Очистка Drupal-артефактов
- Рекомендации по Битрикс

---

### 2. `INSTRUCTION.md`

**Назначение:** Пошаговая инструкция по миграции

**Содержание:**
- Быстрый старт
- Типовые сценарии
- Мониторинг процесса
- Проверка результатов
- Решение проблем
- Рекомендации после миграции

---

### 3. `SEO_MIGRATION_GUIDE.md`

**Назначение:** Полное руководство по SEO-миграции

**Содержание:**
- Обзор SEO-элементов
- Извлечение meta-тегов
- Structured data
- 301-редиректы
- Sitemap и robots.txt
- Проверка после миграции
- Чек-лист миграции
- Метрики успеха

**Объем:** 500+ строк

---

### 4. `SEO_SKILLS_README.md`

**Назначение:** Быстрый старт для SEO-модуля

**Содержание:**
- Что внутри
- Быстрый старт
- SEO-данные которые извлекаются
- Выходные файлы
- SEO-валидация
- 301-редиректы
- Sitemap.xml
- Чек-лист

---

### 5. `skills/seo-site-migration/SKILL.md`

**Назначение:** Спецификация SEO-скилла в формате vercel-labs/agent-skills

**Содержание:**
- Purpose
- SEO Elements to Extract
- Implementation (Python code)
- Migration Checklist
- Usage in Migration Script
- Success Metrics
- Critical Warnings

**Формат:** Agent Skills (Markdown + код)

---

## 📊 Выходные данные

### Для каждой страницы

**Директория:** `bitrix-ready/[page-path]/`

| Файл | Описание |
|------|----------|
| `original.html` | Оригинал с Drupal (со всеми артефактами) |
| `with_media.html` | HTML с замененными путями к медиа |
| `cleaned.html` | Очищенный HTML (без Drupal-артефактов) |
| `seo_data.json` | **Все SEO-данные** страницы |
| `bitrix_seo_fields.json` | Готовые поля для загрузки в Битрикс |
| `forms.json` | Данные форм/калькуляторов (если есть) |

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
  "structured_data": [
    {"type": "json-ld", "data": {...}}
  ],
  "headings": [
    {"level": 1, "text": "Натяжные потолки"},
    {"level": 2, "text": "Преимущества"}
  ],
  "images": [...],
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

### Общий отчет

**Файл:** `bitrix-ready/migration_report.json`

**Содержание:**
- Список всех мигрированных страниц
- Статус каждой страницы
- SEO-score для каждой страницы
- Количество медиафайлов
- Критические проблемы
- Временная метка

---

## 🎯 Сценарии использования

### Сценарий 1: Полная миграция с SEO

```bash
# 1. Запустить миграцию
python artifacts/migration/drupal_to_bitrix_migrator.py

# 2. Проверить отчет
cat artifacts/migration/bitrix-ready/migration_report.json

# 3. Сгенерировать редиректы
python artifacts/migration/seo_tools.py

# 4. Разместить редиректы и sitemap на сервере
```

### Сценарий 2: Только SEO-аудит

```python
from seo_extractor import extract_seo_from_html

html = open("page.html").read()
seo_data = extract_seo_from_html(html, "https://example.com/")

print(f"SEO Score: {seo_data['validation']['score']}/100")
print(f"Critical: {seo_data['validation']['critical']}")
```

### Сценарий 3: Генерация 301-редиректов

```python
from seo_tools import RedirectGenerator

gen = RedirectGenerator(
    donor_base="https://k-potolki.ru",
    bitrix_base="https://k-potolki.intecwork1.ru"
)

# Добавить маппинг
gen.add_redirect("/", "/index.php")
gen.add_redirect("/about", "/about/index.php")

# Сохранить
gen.save_all("redirects/")
```

### Сценарий 4: Проверка после миграции

```python
from seo_tools import SEOMigrationChecker

checker = SEOMigrationChecker("migration_report.json")
results = checker.check_all()

print(f"Success: {results['success_pages']}/{results['total_pages']}")
print(f"Avg SEO Score: {results['avg_seo_score']:.1f}/100")
print(f"Issues: {len(results['issues'])}")
```

---

## 📋 Чек-лист файлов

### Обязательные для миграции
- [x] `drupal_to_bitrix_migrator.py` - главный скрипт
- [x] `seo_extractor.py` - SEO-модуль
- [x] `README.md` - документация
- [x] `INSTRUCTION.md` - инструкция

### Рекомендуемые
- [x] `seo_tools.py` - SEO-инструменты
- [x] `SEO_MIGRATION_GUIDE.md` - руководство по SEO
- [x] `SEO_SKILLS_README.md` - быстрый старт

### Дополнительные
- [x] `skills/seo-site-migration/SKILL.md` - спецификация скилла
- [x] `FILES_INDEX.md` - этот файл

---

## 🔗 Связи между файлами

```
drupal_to_bitrix_migrator.py
    ├── импортирует → seo_extractor.py
    │
    └── использует → seo_tools.py
            │
            └── генерирует → редиректы, sitemap, robots.txt

README.md
    ├── описывает → drupal_to_bitrix_migrator.py
    └── ссылается на → INSTRUCTION.md

SEO_MIGRATION_GUIDE.md
    ├── объясняет → seo_extractor.py
    └── показывает → seo_tools.py

SEO_SKILLS_README.md
    ├── краткая версия → SEO_MIGRATION_GUIDE.md
    └── примеры → seo_extractor.py + seo_tools.py
```

---

## 📞 Поддержка

### При проблемах

1. Проверьте `README.md` - общая информация
2. Проверьте `INSTRUCTION.md` - пошаговые инструкции
3. Проверьте `SEO_MIGRATION_GUIDE.md` - SEO-вопросы
4. Проверьте логи в консоли
5. Проверьте `migration_report.json`

### Полезные команды

```bash
# Проверить версию Python
python --version

# Установить зависимости
pip install requests beautifulsoup4

# Запустить миграцию
python artifacts/migration/drupal_to_bitrix_migrator.py

# Запустить SEO-инструменты
python artifacts/migration/seo_tools.py

# Проверить SEO страницы
python -c "from seo_extractor import extract_seo_from_html; print(extract_seo_from_html(open('page.html').read(), 'https://...')['validation'])"
```

---

**Версия:** 1.0  
**Дата:** Январь 2025  
**Статус:** ✅ Готово к использованию
