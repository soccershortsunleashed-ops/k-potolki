# Инструкция: перенос B1 в Битрикс

Пакет: `artifacts/bitrix-entry-pack/bitrix-entry-pack-2026-04-23-B1.csv`
Контент: `artifacts/bitrix-entry-pack/html/*.content.html`

## Для каждой страницы
1. Открыть/создать страницу по `new_url`.
2. Заполнить поля:
- Название: `name`
- Символьный код: `code`
- H1: `h1`
- META Title: `meta_title`
- META Description: `meta_description`
- Детальное описание (HTML): вставить содержимое файла из `content_html_file`
3. Назначить шаблон согласно колонке `template`.
4. Проверить:
- Хлебные крошки
- CTA/форма
- Корректность ссылок и изображений
- Адаптив на мобильном
5. После сохранения изменить статус страницы в реестре:
- `in_progress` -> `review`

## Критерий готовности B1
- Все 15 страниц имеют статус `review`
- Нет пустых H1/Title/Description
- Контент вставлен в HTML-режиме без поломки верстки
