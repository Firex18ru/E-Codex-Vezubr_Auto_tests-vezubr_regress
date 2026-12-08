# Установка Vezubr Test Repair Kit v2
Распаковать во временную папку. Скопировать содержимое в корень Vezubr_regress (где pytest.ini и .git). Перед заменой AGENTS.md или scripts/failure_sorter.py сохранить старые версии вне репозитория; проверить diff. Не перезаписывать существующий repair/PROGRESS.md. Общие инструкции E:\Codex\AGENTS.md оставить; основные согласованные правила включены в проектный файл. Старый AGENTS_test_repair.md хранить как архив вне рабочей области.

В PowerShell из корня проекта, с активным существующим Python-окружением:
```powershell
 git status --short
 python -m pytest --version
 $baseline = 'repair/baseline/' + (Get-Date -Format 'yyyyMMdd-HHmmss')
 New-Item -ItemType Directory -Path $baseline -ErrorAction Stop
 Copy-Item failures "$baseline/failures" -Recurse -ErrorAction Stop
 Copy-Item screens "$baseline/screens" -Recurse -ErrorAction Stop
 python scripts/failure_sorter.py "$baseline/failures" --screens "$baseline/screens" --out repair/failures_summary.md
```
Если папки содержат несколько прогонов, сначала вручную выделить нужный прогон; сортировщик не может достоверно определить принадлежность к нему. Не смешивать baseline и новые падения. Проверить sorter_warnings.txt и число уникальных тестов. Скриншоты сопоставляются по префиксу имени, при нескольких совпадениях проверить дату. Старые batch-файлы не удаляются, актуальны только перечисленные в индексе. Allure fullName не гарантирует pytest nodeid; для запуска сверить с collect-only.

Открыть в Codex именно Vezubr_regress. Использовать первый промпт из repair/PROMPTS.md. Не запускать полный регресс до разрешения. Для повторного анализа новых падений использовать отдельный каталог вывода, не заменять исходный индекс.

Проверить .gitignore и не коммитить failures/, screens/, repair/baseline/, repair/batches/, repair/failures_summary.md, repair/sorter_warnings.txt, логи и секреты. PROGRESS/KNOWN_ISSUES тоже могут содержать внутренние данные; хранить локально, если политика компании не разрешает Git. Отчёты могут содержать чувствительные данные даже без value полей. Не передавать их внешним сервисам без разрешения.

Сортировщик не меняет тесты и не запускает браузер. Группы являются гипотезами. Не обновлять зависимости ради комплекта. Полный проект и стенд здесь не проверялись.
