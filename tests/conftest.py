"""Фикстуры pytest для тестов проекта."""

import pytest


@pytest.fixture
def card_number() -> str:
    """Номер карты для тестов маскирования."""
    return "7000792289606361"


@pytest.fixture
def account_number() -> str:
    """Номер счёта для тестов маскирования."""
    return "73654108430135874305"


@pytest.fixture
def transactions() -> list[dict]:
    """Список операций для тестов фильтрации и сортировки."""
    return [
        {"id": 1, "state": "EXECUTED", "date": "2018-01-05T00:00:00.000000"},
        {"id": 2, "state": "CANCELED", "date": "2019-04-12T00:00:00.000000"},
        {"id": 3, "state": "EXECUTED", "date": "2020-02-01T00:00:00.000000"},
    ]
