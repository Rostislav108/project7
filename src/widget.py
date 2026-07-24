from datetime import datetime


# Функция маскировки карт/счетов (имя строго по ТЗ)
def mask_account_acr(card_or_account):
    """Функция обрабатывает информацию о картах или счетах."""

    # Разделяем строку на название (Visa Platinum / Счет) и номер
    name, number = card_or_account.split(" ", 1)

    # Приводим номер к чистому виду без пробелов
    clean_number = ''.join(c for c in number if c.isdigit())

    # Маскируем номер в зависимости от типа
    if "Visa" in name or "Maestro" in name or "MasterCard" in name:
        masked_number = f"{clean_number[:4]} **** **** {clean_number[-4:]}"
    else:  # Для счетов
        masked_number = f"****** {clean_number[-4:]}"

    return f"{name} {masked_number}"


# Пример использования первой функции
print(mask_account_acr("Visa Platinum 7000972896963631"))  # Visa Platinum 7000 **** **** 3631
print(mask_account_acr("Счет 736541843135874305"))  # Счет ****** 8743


# Вторая функция — преобразование даты
def get_date(iso_string):
    """
    Принимает дату в ISO-формате (например, '2024-03-11T12:11:16.714078')
    Возвращает строку с датой в формате ДД.ММ.ГГГГ ('11.03.2024').
    Использует модуль datetime.
    """
    date_obj = datetime.fromisoformat(iso_string)
    return date_obj.strftime("%d.%m.%Y")


# Пример использования второй функции
print(get_date('2024-03-11T12:11:16.714078'))  # 11.03.2024



def get_date(iso_string):
    """Функция принимает дату в ISO-формате и возвращает её в формате ДД.ММ.ГГГГ."""

    date_obj = datetime.fromisoformat(iso_string) # Преобразуем строку в объект даты/времени
    return date_obj.strftime("%d.%m.%Y")         # Возвращаем форматированную строку

# Пример использования второй функции
print(get_date('2024-03-11T12:11:16.714078')) # Выведет '11.03.2024'