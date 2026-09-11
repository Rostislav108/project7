"""Модуль отчётов: траты по категории, дням недели и типу дня."""

import json
from datetime import datetime
from functools import wraps
from pathlib import Path
from typing import Any, Callable, Optional

import pandas as pd

REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"
DATE_FORMAT = "%d.%m.%Y %H:%M:%S"
WEEKDAYS = (
    "Понедельник", "Вторник", "Среда", "Четверг",
    "Пятница", "Суббота", "Воскресенье",
)


def report_to_file(filename: Optional[str] = None) -> Callable[..., Any]:
    """Декоратор, который записывает результат отчёта в файл.

    Args:
        filename: имя файла. Если не передано, используется
            имя вида <имя_функции>.json в папке reports.

    Returns:
        Декоратор для функции-отчёта.
    """
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            result = func(*args, **kwargs)
            REPORTS_DIR.mkdir(exist_ok=True)
            if filename:
                target = REPORTS_DIR / filename
            else:
                target = REPORTS_DIR / f"{func.__name__}.json"
            if isinstance(result, pd.DataFrame):
                content = result.to_json(
                    force_ascii=False, orient="records", indent=4, date_format="iso"
                )
            else:
                content = json.dumps(result, ensure_ascii=False, indent=4, default=str)
            target.write_text(content, encoding="utf-8")
            return result
        return wrapper
    return decorator


def _filter_three_months(transactions: pd.DataFrame, date: Optional[str]) -> pd.DataFrame:
    """Оставляет расходы за последние три месяца от указанной даты.

    Args:
        transactions: датафрейм с транзакциями.
        date: дата в формате YYYY-MM-DD. Если не передана — текущая дата.

    Returns:
        Отфильтрованный датафрейм с расходами.
    """
    frame = transactions.copy()
    frame["Дата операции"] = pd.to_datetime(
        frame["Дата операции"], format=DATE_FORMAT, errors="coerce"
    )
    end = pd.to_datetime(date) if date else pd.Timestamp(datetime.now())
    start = end - pd.DateOffset(months=3)
    frame = frame[frame["Дата операции"].notna()]
    frame = frame[(frame["Дата операции"] >= start) & (frame["Дата операции"] <= end)]
    return frame[frame["Сумма платежа"] < 0]


@report_to_file()
def spending_by_category(
    transactions: pd.DataFrame, category: str, date: Optional[str] = None
) -> pd.DataFrame:
    """Возвращает траты по заданной категории за последние три месяца.

    Args:
        transactions: датафрейм с транзакциями.
        category: название категории.
        date: дата в формате YYYY-MM-DD. Если не передана — текущая дата.

    Returns:
        Датафрейм с тратами по категории.
    """
    frame = _filter_three_months(transactions, date)
    frame = frame[frame["Категория"] == category]
    return frame[["Дата операции", "Сумма платежа", "Категория", "Описание"]].reset_index(drop=True)


@report_to_file()
def spending_by_weekday(
    transactions: pd.DataFrame, date: Optional[str] = None
) -> pd.DataFrame:
    """Возвращает средние траты по каждому дню недели за три месяца.

    Args:
        transactions: датафрейм с транзакциями.
        date: дата в формате YYYY-MM-DD. Если не передана — текущая дата.

    Returns:
        Датафрейм со средними тратами по дням недели.
    """
    frame = _filter_three_months(transactions, date)
    frame = frame.assign(
        День_недели=frame["Дата операции"].dt.weekday.map(lambda index: WEEKDAYS[index])
    )
    grouped = (
        frame.groupby("День_недели")["Сумма платежа"].mean().abs().round(2).reset_index()
    )
    return grouped.rename(columns={"Сумма платежа": "Средние траты"})


@report_to_file()
def spending_by_workday(
    transactions: pd.DataFrame, date: Optional[str] = None
) -> pd.DataFrame:
    """Возвращает средние траты в рабочий и выходной день за три месяца.

    Args:
        transactions: датафрейм с транзакциями.
        date: дата в формате YYYY-MM-DD. Если не передана — текущая дата.

    Returns:
        Датафрейм со средними тратами по типу дня.
    """
    frame = _filter_three_months(transactions, date)
    frame = frame.assign(
        Тип_дня=frame["Дата операции"].dt.weekday.map(
            lambda index: "Рабочий день" if index < 5 else "Выходной день"
        )
    )
    grouped = (
        frame.groupby("Тип_дня")["Сумма платежа"].mean().abs().round(2).reset_index()
    )
    return grouped.rename(columns={"Сумма платежа": "Средние траты"})
