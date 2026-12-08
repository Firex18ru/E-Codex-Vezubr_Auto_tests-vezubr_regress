# VezubrWebAuto

Проект автоматизированного тестирования веб-приложения Vezubr.

## Общая информация

- Язык программирования: Python
- Тестовый фреймворк: Pytest
- Архитектура: Page Object Model (POM)
- Общее количество автотестов: 355

## Структура проекта

| Директория | Назначение |
|---|---|
| tests/ | Автоматизированные тесты |
| pages/ | Page Object классы |
| api_pages/ | Работа с API |
| base/ | Базовые классы |
| helpers/ | Вспомогательные функции |
| utilities/ | Утилиты |
| assets/ | Ресурсы проекта |
| reports/ | Отчёты о выполнении тестов |
| failures/ | Информация о падениях тестов |
| repair/ | Материалы по восстановлению тестов |
| scripts/ | Вспомогательные скрипты |

## Запуск автотестов

### Запуск всех тестов

```bash
python -m pytest -s -v
```

### Запуск отдельного теста по названию

```bash
python -m pytest -s -v -k test_ftl_request_republish_lke
```

### Запуск Smoke-тестов на Production

```bash
python -m pytest -m smoke --domain=ru
```

### Получение списка Smoke-тестов без запуска

```bash
python -m pytest -m smoke --domain=ru --collect-only -q
```

### Получение полного списка и количества автотестов

```bash
python -m pytest --collect-only -q
```
