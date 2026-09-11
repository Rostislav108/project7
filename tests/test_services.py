"""Тесты функций модуля services."""

import json

from src.services import cashback_categories, investment_bank, search_by_phones, search_person_transfers, simple_search

TRANSACTIONS = [
    {"Дата операции": "05.12.2021 10:00:00", "Сумма операции": -1000.0,
     "Категория": "Супермаркеты", "Описание": "Пятёрочка"},
    {"Дата операции": "06.12.2021 10:00:00", "Сумма операции": -500.0,
     "Категория": "Супермаркеты", "Описание": "Магнит"},
    {"Дата операции": "07.12.2021 10:00:00", "Сумма операции": -1712.0,
     "Категория": "Фастфуд", "Описание": "KFC"},
    {"Дата операции": "08.11.2021 10:00:00", "Сумма операции": -300.0,
     "Категория": "Связь", "Описание": "Я МТС +7 921 11-22-33"},
    {"Дата операции": "09.12.2021 10:00:00", "Сумма операции": -200.0,
     "Категория": "Связь", "Описание": "Тинькофф Мобиль +7 995 555-55-55"},
    {"Дата операции": "10.12.2021 10:00:00", "Сумма операции": -100.0,
     "Категория": "Связь", "Описание": "МТС Mobile +7 981 333-44-55"},
    {"Дата операции": "11.12.2021 10:00:00", "Сумма операции": -400.0,
     "Категория": "Переводы", "Описание": "Валерий А."},
    {"Дата операции": "12.12.2021 10:00:00", "Сумма операции": -500.0,
     "Категория": "Переводы", "Описание": "ООО Ромашка"},
]


def test_cashback_categories() -> None:
    """Считает кешбэк по категориям за месяц."""
    result = json.loads(cashback_categories(TRANSACTIONS, 2021, 12))

    assert result["Супермаркеты"] == 75
    assert result["Фастфуд"] == 86
    assert result["Связь"] == 15


def test_investment_bank() -> None:
    """Считает отложенную в инвесткопилку сумму."""
    result = investment_bank("2021-12", TRANSACTIONS, 50)

    assert result == 38.0


def test_simple_search_ignores_case() -> None:
    """Ищет по подстроке без учёта регистра."""
    result = json.loads(simple_search(TRANSACTIONS, "магнит"))

    assert len(result) == 1
    assert result[0]["Описание"] == "Магнит"


def test_simple_search_by_category() -> None:
    """Ищет совпадения в категории."""
    result = json.loads(simple_search(TRANSACTIONS, "переводы"))

    assert len(result) == 2


def test_search_by_phones() -> None:
    """Находит транзакции с мобильными номерами."""
    result = json.loads(search_by_phones(TRANSACTIONS))

    assert len(result) == 3


def test_search_by_phones_formats() -> None:
    """Поддерживает разные форматы номеров."""
    data = [
        {"Описание": "Клиент +7 (900) 000-00-00"},
        {"Описание": "Клиент 89000000000"},
    ]
    result = json.loads(search_by_phones(data))

    assert len(result) == 2


def test_search_person_transfers() -> None:
    """Находит переводы физическим лицам."""
    result = json.loads(search_person_transfers(TRANSACTIONS))

    assert len(result) == 1
    assert result[0]["Описание"] == "Валерий А."
