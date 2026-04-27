# Инструкция по миграции страниц с Drupal на 1C-Битрикс

## 📌 Быстрый старт

### Шаг 1: Подготовка

1. Откройте файл `drupal_to_bitrix_migrator.py`
2. Проверьте настройки в начале файла:

```python
DONOR_BASE = "https://k-potolki.ru"           # Сайт-донор
BITRIX_BASE = "https://k-potolki.intecwork1.ru"  # Сайт-приемник
BITRIX_USERNAME = "admin"                     # Логин Битрикс
BITRIX_PASSWORD = "ваш_пароль"                # Пароль Битрикс
```

### Шаг 2: Установка зависимостей

```bash
pip install requests beautifulsoup4
```

### Шаг 3: Настройка списка страниц

В функции `main()` отредактируйте список `pages_to_migrate`:

```python
pages_to_migrate = [
    # Главная страница
    {
        'donor': "https://k-potolki.ru/",
        'bitrix': "/index.php",
    },
    
    # Страница с калькулятором
    {
        'donor': "https://k-potolki.ru/natyazhnye-potolki-tseny/kalkulyator",
        'bitrix': "/natyazhnye-potolki-tseny/kalkulyator/index.php",
        'preserve_forms': True,
    },
    
    # Готовые решения
    {
        'donor': "https://k-potolki.ru/gotovye-resheniya/natyazhnye-potolki-na-kukhnyu",
        'bitrix': "/gotovye-resheniya/natyazhnye-potolki-na-kukhnyu/index.php",
    },
]
```

### Шаг 4: Запуск миграции

```bash
cd C:\Users\konst\Проекты\site_audit\Потолки\artifacts\migration
python drupal_to_bitrix_migrator.py
```

Скрипт:
1. ✅ Авторизуется в Битрикс
2. ✅ Скачает страницу с Drupal
3. ✅ Загрузит все медиафайлы (изображения, CSS, JS)
4. ✅ Очистит HTML от Drupal-артефактов
5. ✅ Загрузит контент в Битрикс
6. ✅ Создаст отчет о миграции

### Шаг 5: Проверка результата

1. Откройте отчет: `artifacts/migration/bitrix-ready/migration_report.json`
2. Проверьте страницу в Битрикс: `https://k-potolki.intecwork1.ru/[путь]`

---

## 🎯 Типовые сценарии

### Сценарий 1: Миграция главной страницы

```python
pages_to_migrate = [
    {
        'donor': "https://k-potolki.ru/",
        'bitrix': "/index.php",
        'download_media': True,      # Скачать все изображения
        'upload_media': True,        # Загрузить в Битрикс
        'preserve_forms': True,      # Сохранить формы (если есть)
    },
]
```

### Сценарий 2: Миграция страницы с калькулятором

```python
pages_to_migrate = [
    {
        'donor': "https://k-potolki.ru/natyazhnye-potolki-tseny/kalkulyator",
        'bitrix': "/natyazhnye-potolki-tseny/kalkulyator/index.php",
        'preserve_forms': True,      # Обязательно! Сохраняет форму
        'download_media': True,
        'upload_media': False,       # Можно не загружать если медиа уже в Битрикс
    },
]
```

### Сценарий 3: Миграция галереи с множеством изображений

```python
pages_to_migrate = [
    {
        'donor': "https://k-potolki.ru/primery-nashikh-rabot",
        'bitrix': "/primery-nashikh-rabot/index.php",
        'download_media': True,      # Скачать все изображения
        'upload_media': True,        # Загрузить в Битрикс
        'preserve_forms': False,     # Форм нет
    },
]
```

### Сценарий 4: Миграция только контента (без медиа)

```python
pages_to_migrate = [
    {
        'donor': "https://k-potolki.ru/o-kompanii",
        'bitrix': "/o-kompanii/index.php",
        'download_media': False,     # Не скачивать медиа
        'upload_media': False,       # Не загружать в Битрикс
        'preserve_forms': False,
    },
]
```

---

## 📊 Мониторинг процесса

Во время выполнения скрипт выводит:

```
============================================================
МИГРАЦИЯ СТРАНИЦЫ
============================================================
Донор:   https://k-potolki.ru/
Битрикс: /index.php
============================================================

[STEP 1] Скачивание HTML...
  [SAVE] Оригинал сохранен: ...

[STEP 2a] Анализ форм...
  [FOUND] Найдено форм: 2

[STEP 3] Скачивание медиафайлов...
  [MEDIA] Скачан: banner_1.jpg
  [MEDIA] Скачан: style.css
  ...

[STEP 4] Очистка от Drupal-артефактов...

[STEP 5] Загрузка медиа в Битрикс...
  [UPLOAD] Файл загружен: /upload/images/migration/banner_1.jpg
  ...

[STEP 6] Загрузка страницы в Битрикс...
[OK] Страница загружена: /index.php

============================================================
[OK] Миграция завершена!
============================================================
```

---

## 🔍 Проверка результатов

### 1. Проверка HTML

Откройте файл `cleaned.html` в папке результата:
- Нет ли `<!-- THEME DEBUG -->` комментариев
- Пути к изображениям заменены на `/upload/...`
- Формы имеют корректные классы

### 2. Проверка в Битрикс

1. Откройте админку Битрикс: `https://k-potolki.intecwork1.ru/bitrix/admin/`
2. Перейдите: Контент → Структура сайта
3. Найдите загруженную страницу
4. Откройте в режиме редактирования

### 3. Проверка на публичной части

1. Откройте страницу: `https://k-potolki.intecwork1.ru/[путь]`
2. Проверьте:
   - ✅ Все изображения отображаются
   - ✅ Стили применены корректно
   - ✅ Формы работают
   - ✅ Нет битых ссылок

---

## ⚠️ Возможные проблемы и решения

### Проблема: Не удалось авторизоваться в Битрикс

**Решение:**
1. Проверьте логин/пароль в файле скрипта
2. Убедитесь что пользователь имеет права администратора
3. Проверьте доступность админки: `https://k-potolki.intecwork1.ru/bitrix/admin/`

### Проблема: Не загружаются изображения

**Решение:**
1. Проверьте права на запись в `/upload/` через FTP/админку
2. Убедитесь что не превышен лимит размера файла
3. Проверьте настройки PHP: `upload_max_filesize`, `post_max_size`

### Проблема: Ошибка при загрузке страницы

**Решение:**
1. Проверьте что путь существует в структуре сайта
2. Создайте директорию вручную через админку Битрикс
3. Проверьте логи Битрикс: Настройки → Инструменты → Журнал событий

### Проблема: Drupal-артефакты в контенте

**Решение:**
1. Добавьте новые паттерны в `DRUPAL_ARTIFACTS_PATTERNS`
2. Проверьте исходный HTML вручную
3. Запустите очистку повторно

---

## 📁 Результаты миграции

После завершения в папке `artifacts/migration/bitrix-ready/` появятся:

```
bitrix-ready/
├── index.php/                    # Главная страница
│   ├── original.html             # Оригинал с Drupal
│   ├── with_media.html           # С замененными путями
│   ├── cleaned.html              # Очищенная версия
│   └── forms.json                # Данные форм
├── katalog/                      # Другие страницы
│   └── ...
└── migration_report.json         # Общий отчет
```

### migration_report.json

```json
[
  {
    "donor_url": "https://k-potolki.ru/",
    "bitrix_path": "/index.php",
    "timestamp": "2025-01-15 14:30:00",
    "steps": {
      "download": true,
      "media_download": true,
      "clean": true,
      "media_upload": true,
      "page_upload": true
    },
    "original_size": 59310,
    "cleaned_size": 34475,
    "media_count": 25,
    "uploaded_count": 25,
    "forms": 2,
    "title": "Натяжные потолки",
    "success": true
  }
]
```

---

## 🎓 Рекомендации

### После миграции:

1. **Настройте ЧПУ** (человеко-понятные URL)
   - Админка → Настройки → Настройки продукта → Сайты → Список сайтов
   - Редактируйте сайт → вкладка "Дополнительно"

2. **Настройте редиректы** со старых URL на новые
   ```
   /old-drupal-url → /new-bitrix-url
   ```

3. **Проверьте SEO**:
   - Title, Description, Keywords
   - H1 заголовки
   - Alt у изображений

4. **Добавьте страницы в меню**
   - Админка → Контент → Меню

5. **Настройте кэширование**
   - Настройки → Настройки продукта → Автокеширование

### Для динамического контента:

Если страница использует Drupal Views/Blocks:

1. Создайте инфоблок в Битрикс
2. Наполните элементами
3. Используйте комплексный компонент для вывода
4. Настройте шаблон компонента

---

## 📞 Поддержка

При возникновении проблем:

1. Проверьте `migration_report.json`
2. Изучите консольный вывод
3. Проверьте логи Битрикс
4. Убедитесь что оба сайта доступны

---

**Версия инструкции:** 1.0  
**Дата:** Январь 2025
