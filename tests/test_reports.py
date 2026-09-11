"""Тесты функций модуля reports."""

import pandas as pd

from src.reports import REPORTS_DIR, spending_by_category, spending_by_weekday, spending_by_workday

FRAME = pd.DataFrame(
    [
        {"Дата операции": "01.12.2021 10:00:00", "Категория": "Супермаркеты",
         "Сумма платежа": -1000.0, "Описание": "Пятёрочка"},
        {"Дата операции": "02.12.2021 10:00:00", "Категория": "Фастфуд",
         "Сумма платежа": -500.0, "Описание": "KFC"},
        {"Дата операции": "04.12.2021 10:00:00", "Категория": "Супермаркеты",
         "Сумма платежа": -2000.0, "Описание": "Магнит"},
    ]
)


def test_spending_by_category() -> None:
    """Возвращает траты только по заданной категории."""
    result = spending_by_category(FRAME, "Супермаркеты", "2021-12-31")

    assert len(result) == 2
    assert set(result["Категория"]) == {"Супермаркеты"}


def test_spending_by_category_writes_file() -> None:
    """Декоратор записывает результат отчёта в файл."""
    spending_by_category(FRAME, "Фастфуд", "2021-12-31")

    assert (REPORTS_DIR / "spending_by_category.json").exists()


def test_spending_by_weekday() -> None:
    """Считает средние траты по дням недели."""
    result = spending_by_weekday(FRAME, "2021-12-31")

    assert "День_недели" in result.columns
    assert "Средние траты" in result.columns
    assert len(result) >= 2


def test_spending_by_workday() -> None:
    """Считает средние траты по типу дня."""
    result = spending_by_workday(FRAME, "2021-12-31")

    assert set(result["Тип_дня"]) == {"Рабочий день", "Выходной день"}
