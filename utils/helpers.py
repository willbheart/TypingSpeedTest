"""
Вспомогательные функции
"""

import os
from typing import Any


def ensure_directory_exists(filepath: str) -> bool:
    """
    Убедиться, что директория для файла существует

    Args:
        filepath: Путь к файлу

    Returns:
        bool: True если директория существует или создана
    """
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        try:
            os.makedirs(directory)
            return True
        except OSError:
            return False
    return True


def safe_json_load(filepath: str, default: Any = None) -> Any:
    """
    Безопасная загрузка JSON файла

    Args:
        filepath: Путь к JSON файлу
        default: Значение по умолчанию при ошибке

    Returns:
        Any: Загруженные данные или значение по умолчанию
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            import json
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError, IOError):
        return default


def format_time(seconds: float) -> str:
    """
    Форматирование времени в читаемый вид

    Args:
        seconds: Количество секунд

    Returns:
        str: Отформатированное время
    """
    if seconds < 60:
        return f"{int(seconds)}с"
    elif seconds < 3600:
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes}м {secs}с"
    else:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        return f"{hours}ч {minutes}м"