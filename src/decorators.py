"""Модуль с декоратором логирования выполнения функций."""

import functools
from typing import Any, Callable, Optional, TypeVar, cast

F = TypeVar("F", bound=Callable[..., Any])


def log(filename: Optional[str] = None) -> Callable[[F], F]:
    """Возвращает декоратор, логирующий вызов функции.

    Args:
        filename: Имя файла для записи логов. Если не указано,
            логи выводятся в консоль.

    Returns:
        Декоратор функции.
    """
    def decorator(func: F) -> F:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                result = func(*args, **kwargs)
                log_message = f"{func.__name__} ok"
            except Exception as error:
                log_message = f"{func.__name__} error: {error}. "
                log_message += f"Inputs: {args}, {kwargs}"
                _write_log(log_message, filename)
                raise
            else:
                _write_log(log_message, filename)
                return result

        return cast(F, wrapper)

    return decorator


def _write_log(message: str, filename: Optional[str]) -> None:
    """Записывает сообщение в файл или выводит в консоль.

    Args:
        message: Текст лога.
        filename: Имя файла для записи. Если None — вывод в консоль.
    """
    if filename:
        with open(filename, "a", encoding="utf-8") as file:
            file.write(message + "\n")
    else:
        print(message)
