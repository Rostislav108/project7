"""Модуль с общими функциями: чтение данных, работа с датами и настройками."""

import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, cast

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
SETTINGS_FILE = PROJECT_ROOT / "user_settings.json"
OPERATIONS_FILE = DATA_DIR / "operations.xlsx"

DATE_FORMATS = (
    "%d.%m.%Y %H:%M:%S",
    "%d.%m.%Y",
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%d",
)


def read_transactions_excel(file_path: str | Path = OPERATIONS_FILE) -> list[dict[str, Any]]:
    """Читает транзакции из Excel-файла и возвращает список словарей.

    Args:
        file_path: путь к Excel-файлу с операциями.

    Returns:
        Список словарей, где ключи — названия колонок файла.
    """
    frame = pd.read_excel(file_path)
    records = [
        {
            str(key): (None if pd.isna(value) else value)
            for key, value in row.items()
        }
        for row in frame.to_dict(orient="records")
    ]
    return cast(list[dict[str, Any]], records)


def read_user_settings(file_path: str | Path = SETTINGS_FILE) -> dict[str, Any]:
    """Читает пользовательские настройки валют и акций.

    Args:
        file_path: путь к JSON-файлу с настройками.

    Returns:
        Словарь с ключами user_currencies и user_stocks.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        settings: dict[str, Any] = json.load(file)
    return settings


def parse_date(value: str) -> datetime:
    """Преобразует строку с датой в объект datetime.

    Args:
        value: строка с датой в поддерживаемом формате.

    Returns:
        Объект datetime.

    Raises:
        ValueError: если распознать дату не удалось.
    """
    for date_format in DATE_FORMATS:
        try:
            return datetime.strptime(value, date_format)
        except (ValueError, TypeError):
            continue
    raise ValueError(f"Не удалось распознать дату: {value}")


def get_greeting(moment: datetime) -> str:
    """Возвращает приветствие в зависимости от времени суток.

    Args:
        moment: дата и время, для которых нужно приветствие.

    Returns:
        Одно из приветствий: «Доброе утро», «Добрый день»,
        «Добрый вечер», «Доброй ночи».
    """
    hour = moment.hour
    if 6 <= hour < 12:
        return "Доброе утро"
    if 12 <= hour < 18:
        return "Добрый день"
    if 18 <= hour < 23:
        return "Добрый вечер"
    return "Доброй ночи"


def get_period(date: datetime, period: str = "M") -> tuple[datetime, datetime]:
    """Возвращает диапазон дат (начало, конец) для указанного периода.

    Args:
        date: входящая дата.
        period: W — неделя, M — месяц, Y — год, ALL — все данные.

    Returns:
        Кортеж (начало периода, конец периода).
    """
    if period == "W":
        start = (date - timedelta(days=date.weekday())).replace(
            hour=0, minute=0, second=0, microsecond=0
        )
    elif period == "Y":
        start = date.replace(
            month=1, day=1, hour=0, minute=0, second=0, microsecond=0
        )
    elif period == "ALL":
        start = datetime.min
    else:
        start = date.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    end = date.replace(hour=23, minute=59, second=59, microsecond=0)
    return start, end


def filter_by_period(
    transactions: list[dict[str, Any]], start: datetime, end: datetime
) -> list[dict[str, Any]]:
    """Оставляет транзакции, попавшие в диапазон дат.

    Args:
        transactions: список словарей с транзакциями.
        start: начало периода.
        end: конец периода.

    Returns:
        Список транзакций в диапазоне.
    """
    result = []
    for transaction in transactions:
        try:
            moment = parse_date(str(transaction.get("Дата операции", "")))
        except ValueError:
            continue
        if start <= moment <= end:
            result.append(transaction)
    return result
