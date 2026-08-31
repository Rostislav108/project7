"""Модуль с функциями маскирования банковских карт и счетов."""

import logging
import os

os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("masks")
file_handler = logging.FileHandler(
    os.path.join("logs", "masks.log"), mode="w", encoding="utf-8"
)
file_formatter = logging.Formatter(
    "%(asctime)s %(module)s %(levelname)s: %(message)s"
)
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)
logger.setLevel(logging.DEBUG)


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
        logger.error(f"Неверный номер карты: {card_number}")
        raise ValueError("Номер карты должен содержать 16 цифр")
    logger.info(f"Карта успешно замаскирована: {card_number}")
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
        logger.error(f"Неверный номер счёта: {account_number}")
        raise ValueError("Номер счёта должен содержать не менее 4 цифр")
    logger.info(f"Счёт успешно замаскирован: {account_number}")
    return f"**{account_number[-4:]}"
