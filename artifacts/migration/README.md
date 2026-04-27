# Миграция с Drupal на 1C-Битрикс

## 📋 Описание

Инструмент для автоматической миграции страниц с сайта на Drupal на сайт на 1C-Битрикс.

**Особенности:**
- ✅ Полное скачивание HTML страниц
- ✅ Автоматическая загрузка изображений, CSS, JS, видео
- ✅ Очистка от Drupal-артефактов (THEME DEBUG, webform IDs, etc.)
- ✅ Сохранение форм и калькуляторов
- ✅ Автоматическая загрузка контента в Битрикс через API
- ✅ Подробное логирование и отчеты

## 🔧 Требования

```
Python 3.8+
requests
beautifulsoup4
```

Установка зависимостей:
```bash
pip install requests beautifulsoup4
```

## ⚙️ Конфигурация

Откройте файл `drupal_to_bitrix_migrator.py` и настройте:

```python
# Сайт-донор (Drupal)
DONOR_BASE = "https://k-potolki.ru"

# Сайт-приемник (Битрикс)
BITRIX_BASE = "https://k-potolki.intecwork1.ru"

# Учетные данные Битрикс
BITRIX_USERNAME = "admin"
BITRIX_PASSWORD = "ваш_пароль"

# Локальные директории
ROOT = Path(r"C:\Users\...\Проекты\site_audit\Потолки")
```

## 🚀 Использование

### Быстрый старт

```bash
python drupal_to_bitrix_migrator.py
```

### Миграция конкретных страниц

Отредактируйте список `pages_to_migrate` в функции `main()`:

```python
pages_to_migrate = [
    {
        'donor': "https://k-potolki.ru/",
        'bitrix': "/index.php",
    },
    {
        'donor': "https://k-potolki.ru/natyazhnye-potolki-tseny/kalkulyator",
        'bitrix': "/natyazhnye-potolki-tseny/kalkulyator/index.php",
        'preserve_forms': True,  # Сохранить форму калькулятора
    },
    {
        'donor': "https://k-potolki.ru/gotovye-resheniya/natyazhnye-potolki-na-kukhnyu",
        'bitrix': "/gotovye-resheniya/natyazhnye-potolki-na-kukhnyu/index.php",
    },
]
```

### Параметры миграции

Для каждой страницы можно указать:

| Параметр | Тип | По умолчанию | Описание |
|----------|-----|--------------|----------|
| `donor` | str | обязательно | URL на сайте-доноре |
| `bitrix` | str | обязательно | Путь в Битрикс (с `/index.php`) |
| `download_media` | bool | True | Скачивать ли медиафайлы локально |
| `upload_media` | bool | True | Загружать ли медиа в Битрикс |
| `preserve_forms` | bool | True | Сохранять ли формы (калькуляторы, заявки) |

## 📁 Структура выходных данных

```
artifacts/migration/
├── donor-content/          # Скачанный контент с донора
│   └── media/              # Медиафайлы (изображения, CSS, JS)
│       ├── images/
│       ├── css/
│       ├── js/
│       └── videos/
├── bitrix-ready/           # Готовый для Битрикс контент
│   ├── [page-path]/
│   │   ├── original.html   # Оригинальная версия
│   │   ├── with_media.html # С замененными путями к медиа
│   │   ├── cleaned.html    # Очищенная от Drupal-артефактов
│   │   └── forms.json      # Данные форм (если есть)
│   └── migration_report.json  # Отчет о миграции
```

## 🧹 Очистка Drupal-артефактов

Скрипт автоматически удаляет:

- `<!-- THEME DEBUG -->` комментарии
- `webform-client-form-XXX` ID форм
- `/sites/default/files/` пути
- Drupal JavaScript settings
- Drupal-specific CSS классы

## 🎯 Особенности миграции

### Главная страница
```python
{
    'donor': DONOR_BASE + "/",
    'bitrix': "/index.php",
}
```

### Страницы с калькуляторами
```python
{
    'donor': DONOR_BASE + "/natyazhnye-potolki-tseny/kalkulyator",
    'bitrix': "/natyazhnye-potolki-tseny/kalkulyator/index.php",
    'preserve_forms': True,  # Важно!
}
```

### Страницы с галереями
```python
{
    'donor': DONOR_BASE + "/primery-nashikh-rabot",
    'bitrix': "/primery-nashikh-rabot/index.php",
    'download_media': True,  # Много изображений
}
```

## 📊 Отчетность

После миграции создается файл `migration_report.json` со следующей информацией:

- URL страницы-донора
- Путь в Битрикс
- Временная метка
- Статус каждого этапа (скачивание, очистка, загрузка)
- Количество медиафайлов
- Данные о формах
- Итоговый статус успеха

## 🔍 Проверка результата

После миграции:

1. **Откройте страницу в Битрикс**
   ```
   https://k-potolki.intecwork1.ru/[путь-страницы]
   ```

2. **Проверьте отображение**
   - Все ли изображения загрузились
   - Корректно ли работают стили
   - Нет ли Drupal-артефактов

3. **Проверьте формы**
   - Работают ли калькуляторы
   - Отправляются ли заявки
   - Корректна ли валидация

4. **SEO проверка**
   - Title страницы
   - Meta description
   - H1 заголовок

## ⚠️ Ограничения

1. **Динамический контент**: Страницы, использующие Drupal Views/Blocks, требуют ручной настройки через инфоблоки Битрикс

2. **Сложные формы**: Калькуляторы с JavaScript логикой могут требовать доработки

3. **Модули Drupal**: Специфичные модули (например, Ubercart) не мигрируются автоматически

4. **URL редиректы**: После миграции настройте 301 редиректы со старых URL на новые

## 📚 Рекомендации по Bitrix

Согласно [официальной документации 1C-Bitrix](https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=43&LESSON_ID=2811):

> Не сравнивать архитектуры, а понимать как реализовать в Bitrix

### Drupal → Bitrix аналогии:

| Drupal | Bitrix |
|--------|--------|
| Node | Информационная страница / Элемент инфоблока |
| Block | Компонент в шаблоне сайта |
| View | Комплексный компонент с инфоблоком |
| Webform | Форма с обработчиком |
| Theme | Шаблон сайта + шаблоны компонентов |

## 🛠️ Решение проблем

### Ошибка авторизации в Битрикс
- Проверьте логин/пароль
- Убедитесь что пользователь имеет права на редактирование контента
- Проверьте что сессия не истекла

### Не загружаются файлы
- Проверьте права на запись в директорию `/upload/`
- Убедитесь что не превышен лимит размера файла
- Проверьте настройки PHP (`upload_max_filesize`, `post_max_size`)

### Ошибки при загрузке страницы
- Проверьте что путь существует в структуре сайта
- Убедитесь что сессия активна (sessid)
- Проверьте логи Битрикс

## 📞 Поддержка

При возникновении проблем:
1. Проверьте файл `migration_report.json`
2. Изучите логи в консоли
3. Проверьте доступность сайтов-донора и приемника

## 📝 Changelog

### v1.0.0
- Первая версия
- Базовая миграция страниц
- Загрузка медиафайлов
- Очистка Drupal-артефактов
- Интеграция с Битрикс API
