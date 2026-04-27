# Настройка прокси для миграции

## 🌐 Прокси-сервер проекта

**Провайдер:** Webshare.io  
**Тип:** Ротируемый прокси

### Конфигурация

```python
PROXY_CONFIG = {
    'http': 'http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/',
    'https': 'http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/',
}
```

### Где используется

| Скрипт | Использование прокси |
|--------|---------------------|
| `check_missing_pages.py` | ✅ Проверка страниц Битрикс |
| `drupal_to_bitrix_migrator.py` | ✅ Скачивание с донора |
| `migrate_batch_1.py` | ✅ Миграция первой пачки |
| `seo_extractor.py` | ❌ Не нужен (локальная обработка) |
| `seo_tools.py` | ❌ Не нужен (генерация файлов) |

---

## 🔧 Настройка в скриптах

### 1. check_missing_pages.py

Прокси используется для проверки доступности страниц на Битрикс:

```python
session = create_session_with_proxy()
session.proxies.update(PROXY_CONFIG)
```

### 2. drupal_to_bitrix_migrator.py

Прокси используется в DonorScraper для скачивания страниц:

```python
class DonorScraper:
    def __init__(self, ...):
        self.session = requests.Session()
        if USE_PROXY:
            self.session.proxies.update(PROXY_CONFIG)
```

**Переключатель:**
```python
USE_PROXY = True  # Включить
USE_PROXY = False  # Выключить
```

---

## 🚀 Запуск с прокси

### Проверка отсутствующих страниц

```bash
cd C:\Users\konst\Проекты\site_audit\Потолки\artifacts\migration
python check_missing_pages.py
```

**Вывод:**
```
[PROXY] Настройка прокси...
    Прокси: http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/
```

### Миграция первой пачки

```bash
python migrate_batch_1.py
```

**Вывод:**
```
[PROXY] Включен прокси: http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/
```

---

## ✅ Преимущества прокси

1. **Анонимность** - Скрывает ваш реальный IP
2. **Обход блокировок** - Если сайт-донор блокирует частые запросы
3. **Ротация** - Автоматическая смена IP адрессов
4. **Стабильность** - Избегание rate limiting

---

## ⚠️ Возможные проблемы

### 1. Медленная скорость

**Решение:** Уменьшите количество одновременных запросов
```python
REQUEST_TIMEOUT = 60  # Увеличьте таймаут
time.sleep(3)  # Увеличьте паузу между запросами
```

### 2. Ошибки подключения

**Решение:** Проверьте баланс Webshare и лимиты
```bash
curl --proxy "http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/" https://ipv4.webshare.io/
```

### 3. Таймауты

**Решение:** Увеличьте таймауты
```python
REQUEST_TIMEOUT = 90  # Вместо 60
MAX_RETRIES = 5  # Вместо 3
```

---

## 🔍 Проверка работы прокси

### Тест через curl

```bash
curl --proxy "http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/" https://ipv4.webshare.io/
```

### Тест через Python

```python
import requests

PROXY_CONFIG = {
    'http': 'http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/',
    'https': 'http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/',
}

response = requests.get('https://ipv4.webshare.io/', proxies=PROXY_CONFIG)
print(f"Proxy IP: {response.text}")
```

---

## 📊 Мониторинг

### Логи прокси

При запуске скриптов вы увидите:

```
[PROXY] Включен прокси: http://guksxril-rotate:kl9ozi3bzmdp@p.webshare.io:80/
```

### Статистика запросов

Webshare предоставляет панель управления:
- Количество запросов
- Потраченный трафик
- Ошибки подключения

---

## 🔄 Отключение прокси

Если нужно запустить без прокси (например, для локальной разработки):

### В drupal_to_bitrix_migrator.py

```python
USE_PROXY = False  # Измените в начале файла
```

### В check_missing_pages.py

Закомментируйте настройку прокси:

```python
# session.proxies.update(PROXY_CONFIG)
```

---

**Версия:** 1.0  
**Дата:** Январь 2025  
**Прокси:** Webshare.io (guksxril-rotate)
