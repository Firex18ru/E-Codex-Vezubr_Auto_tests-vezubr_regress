import os

# Что игнорировать (добавьте сюда свои папки)
IGNORE = {
    'venv', '.venv', 'env', '__pycache__', '.git', '.idea',
    '.pytest_cache', 'allure-report', 'allure_results',
    'node_modules', 'dist', 'build', '.egg-info'
}


def tree(dir_path='.', prefix='', is_last=True, result=None):
    if result is None:
        result = []

    # Получаем содержимое, исключая мусор
    try:
        entries = os.listdir(dir_path)
    except PermissionError:
        return result

    # Фильтруем: убираем игнорируемые папки и скрытые файлы/папки
    filtered = []
    for e in entries:
        full = os.path.join(dir_path, e)
        if os.path.isdir(full):
            if e not in IGNORE and not e.startswith('.'):
                filtered.append((e, True))
        else:
            if not e.startswith('.') and not e.endswith('.pyc'):
                filtered.append((e, False))

    # Сортируем: папки первыми, потом файлы
    filtered.sort(key=lambda x: (not x[1], x[0].lower()))

    for i, (name, is_dir) in enumerate(filtered):
        is_last_item = (i == len(filtered) - 1)
        connector = '└── ' if is_last_item else '├── '
        result.append(f"{prefix}{connector}{name}")

        if is_dir:
            extension = '    ' if is_last_item else '│   '
            tree(os.path.join(dir_path, name), prefix + extension, is_last_item, result)

    return result


# Генерируем и сохраняем
lines = ["Структура автотестов", ""] + tree('.')
with open('STRUCTURE.md', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

print(f"✅ Готово! Строк: {len(lines)}")
print("Файл: STRUCTURE.md")