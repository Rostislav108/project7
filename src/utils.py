"""Модуль для чтения данных о финансовых транзакциях из JSON-файла."""

import json
import logging
import os
from typing import List

os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("utils")
file_handler = logging.FileHandler(
    os.path.join("logs", "utils.log"), mode="w", encoding="utf-8"
)
file_formatter = logging.Formatter(
    "%(asctime)s %(module)s %(levelname)s: %(message)s"
)
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)
logger.setLevel(logging.DEBUG)


def read_transactions(file_path: str) -> List[dict]:
    """Возвращает список транзакций из JSON-файла.

    Args:
        file_path: Путь к JSON-файлу с данными о транзакциях.

    Returns:
        Список словарей с данными о транзакциях. Пустой список,
        если файл пуст, содержит не список или не найден.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        logger.error(f"Файл не найден: {file_path}")
        return []
    except json.JSONDecodeError:
        logger.error(f"Ошибка чтения JSON из файла: {file_path}")
        return []
    if not isinstance(data, list):
        logger.error(f"Файл {file_path} содержит не список")
        return []
    logger.info(f"Успешно загружено транзакций: {len(data)}")
    return data
