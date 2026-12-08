@echo off
chcp 65001 >nul
tree /F /A | findstr /V /C:"__pycache__" /C:".git" /C:"venv" /C:".pytest_cache" /C:"allure-report" /C:".idea" /C:"External Libraries" > structure_raw.txt

:: Убираем пустые ветки (строки только из символов дерева без текста)
powershell -Command "Get-Content structure_raw.txt | Where-Object { $_ -match '[a-zA-Zа-яА-Я0-9]' } | Set-Content structure.md -Encoding UTF8"
del structure_raw.txt