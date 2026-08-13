"""Модуль с функциями маскирования банковских карт и счетов."""


def get_mask_card_number(card_number: str) -> str:
    """Возвращает замаскированный номер карты: XXXX XX** **** XXXX.

    Args:
        card_number: номер карты в виде строки из 16 цифр.

    Returns:
        Замаскированный номер карты.

    Raises:
        ValueError: если номер карты не состоит из 16 цифр.
    """
    if not card_number.isdigit() or len(card_number) != 16:
        raise ValueError("Номер карты должен содержать 16 цифр")
    return f"{card_number[:4]} {card_number[4:6]}** **** {card_number[12:]}"


def get_mask_account(account_number: str) -> str:
    """Возвращает замаскированный номер счёта: **XXXX.

    Args:
        account_number: номер счёта в виде строки цифр.

    Returns:
        Замаскированный номер счёта.

    Raises:
        ValueError: если номер счёта содержит нецифровые символы
            или его длина меньше 4 символов.
    """
    if not account_number.isdigit() or len(account_number) < 4:
        raise ValueError("Номер счёта должен содержать не менее 4 цифр")
    return f"**{account_number[-4:]}"
