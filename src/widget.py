"""Модуль с функциями для работы с данными карт и счетов."""

from src.masks import get_mask_account, get_mask_card_number


def mask_account_card(account_info: str) -> str:
    """Маскирует номер карты или счёта в переданной строке.

    Args:
        account_info: строка вида "Visa Platinum 7000792289606361"
            или "Счет 73654108430135874305".

    Returns:
        Строка с замаскированным номером.

    Raises:
        ValueError: если передана пустая строка или в строке нет номера.
    """
    if not account_info:
        raise ValueError("Передана пустая строка")
    parts = account_info.rsplit(" ", 1)
    if len(parts) != 2:
        raise ValueError("Не удалось определить номер в строке")
    name, number = parts
    if name.lower() == "счет":
        masked = get_mask_account(number)
    else:
        masked = get_mask_card_number(number)
    return f"{name} {masked}"


def get_date(date_str: str) -> str:
    """Преобразует дату из ISO-формата в формат ДД.ММ.ГГГГ.

    Args:
        date_str: строка вида "2024-03-11T02:26:18.671407".

    Returns:
        Дата в формате "11.03.2024".

    Raises:
        ValueError: если строка не является корректной датой.
    """
    date_part = date_str.split("T")[0]
    try:
        year, month, day = date_part.split("-")
    except ValueError as exc:
        raise ValueError("Некорректный формат даты") from exc
    return f"{day}.{month}.{year}"
