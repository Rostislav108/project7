"""Тесты функций маскирования карт и счетов."""

import pytest

from src.masks import get_mask_account, get_mask_card_number


@pytest.mark.parametrize(
    "card_number, expected",
    [
        ("7000792289606361", "7000 79** **** 6361"),
        ("1234567890123456", "1234 56** **** 3456"),
        ("0000000000000000", "0000 00** **** 0000"),
    ],
)
def test_get_mask_card_number(card_number: str, expected: str) -> None:
    """Проверяет маскирование номера карты."""
    assert get_mask_card_number(card_number) == expected


def test_get_mask_card_number_invalid_length() -> None:
    """Проверяет ошибку при некорректной длине номера карты."""
    with pytest.raises(ValueError):
        get_mask_card_number("1234")


@pytest.mark.parametrize(
    "account_number, expected",
    [
        ("73654108430135874305", "**4305"),
        ("1234567890", "**7890"),
    ],
)
def test_get_mask_account(account_number: str, expected: str) -> None:
    """Проверяет маскирование номера счёта."""
    assert get_mask_account(account_number) == expected
