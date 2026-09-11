"""Тесты общих функций модуля utils."""

import json
from datetime import datetime

import pytest

from src.utils import filter_by_period, get_greeting, get_period, parse_date, read_user_settings


def test_parse_date_full_format() -> None:
    """Распознаёт дату с временем в формате dd.mm.yyyy."""
    assert parse_date("31.12.2021 16:44:00") == datetime(2021, 12, 31, 16, 44, 0)


def test_parse_date_iso_format() -> None:
    """Распознаёт дату в формате ISO."""
    assert parse_date("2021-12-31") == datetime(2021, 12, 31)


def test_parse_date_invalid() -> None:
    """Бросает ошибку для некорректной даты."""
    with pytest.raises(ValueError):
        parse_date("не дата")


@pytest.mark.parametrize(
    ("hour", "expected"),
    [(6, "Доброе утро"), (11, "Доброе утро"), (12, "Добрый день"),
     (17, "Добрый день"), (18, "Добрый вечер"), (22, "Добрый вечер"),
     (23, "Доброй ночи"), (3, "Доброй ночи")],
)
def test_get_greeting(hour: int, expected: str) -> None:
    """Возвращает приветствие в зависимости от часа."""
    assert get_greeting(datetime(2021, 12, 31, hour, 0, 0)) == expected


def test_get_period_month() -> None:
    """Возвращает диапазон текущего месяца."""
    start, end = get_period(datetime(2021, 12, 15, 10, 0, 0), "M")
    assert start == datetime(2021, 12, 1, 0, 0, 0)
    assert end == datetime(2021, 12, 15, 23, 59, 59)


def test_get_period_year() -> None:
    """Возвращает диапазон с начала года."""
    start, _ = get_period(datetime(2021, 12, 15), "Y")
    assert start == datetime(2021, 1, 1, 0, 0, 0)


def test_filter_by_period() -> None:
    """Оставляет только транзакции внутри диапазона."""
    transactions = [
        {"Дата операции": "01.12.2021 10:00:00", "id": 1},
        {"Дата операции": "15.11.2021 10:00:00", "id": 2},
        {"Дата операции": "31.12.2021 23:00:00", "id": 3},
    ]
    result = filter_by_period(
        transactions, datetime(2021, 12, 1), datetime(2021, 12, 31, 23, 59, 59)
    )
    assert [item["id"] for item in result] == [1, 3]


def test_read_user_settings(tmp_path) -> None:
    """Читает настройки из JSON-файла."""
    file_path = tmp_path / "user_settings.json"
    file_path.write_text(
        json.dumps({"user_currencies": ["USD"], "user_stocks": ["AAPL"]}),
        encoding="utf-8",
    )
    settings = read_user_settings(file_path)
    assert settings["user_currencies"] == ["USD"]
    assert settings["user_stocks"] == ["AAPL"]
