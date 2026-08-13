"""Тесты функций виджета."""

import pytest

from src.widget import get_date, mask_account_card


@pytest.mark.parametrize(
    "account_info, expected",
    [
        ("Visa Platinum 7000792289606361",
         "Visa Platinum 7000 79** **** 6361"),
        ("Счет 73654108430135874305", "Счет **4305"),
        ("Maestro 1596837868705199", "Maestro 1596 83** **** 5199"),
    ],
)
def test_mask_account_card(account_info: str, expected: str) -> None:
    """Проверяет маскирование карты или счёта в строке."""
    assert mask_account_card(account_info) == expected


def test_mask_account_card_empty_string() -> None:
    """Проверяет ошибку при пустой строке."""
    with pytest.raises(ValueError):
        mask_account_card("")


@pytest.mark.parametrize(
    "date_str, expected",
    [
        ("2024-03-11T02:26:18.671407", "11.03.2024"),
        ("2019-12-31T23:59:59", "31.12.2019"),
    ],
)
def test_get_date(date_str: str, expected: str) -> None:
    """Проверяет преобразование даты в формат ДД.ММ.ГГГГ."""
    assert get_date(date_str) == expected
