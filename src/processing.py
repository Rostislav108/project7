from datetime import datetime  # Импорт необходим для функции сортировки


def filter_by_state(operations_list, state="EXECUTED"):
    """
    Фильтрует список банковских операций по статусу.

    Args:
        operations_list (list): Список словарей с операциями.
        state (str, optional): Статус операции. По умолчанию "EXECUTED".

    Returns:
        list: Отфильтрованный список операций.
    """
    return [op for op in operations_list if op.get('state') == state]


def sort_by_date(operations_list, reverse=False):
    """
    Сортирует список банковских операций по дате.

    Args:
        operations_list (list): Список словарей с операциями.
        reverse (bool, optional): Порядок сортировки. False — возрастающий,
            True — убывающий. По умолчанию False.

    Returns:
        list: Сортированный список операций.
    """

    def extract_datetime(op):
        date_str = op['date'].split('.')[0]
        return datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%S")

    return sorted(
        operations_list,
        key=extract_datetime,
        reverse=reverse
    )