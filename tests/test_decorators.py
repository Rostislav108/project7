"""Тесты декоратора log из модуля decorators."""

import pytest

from src.decorators import log


def test_log_to_console_success(capsys) -> None:
    """Логирует успешный вызов в консоль."""
    @log()
    def my_function(x, y):
        return x + y

    assert my_function(1, 2) == 3
    captured = capsys.readouterr()
    assert captured.out.strip() == "my_function ok"


def test_log_to_console_error(capsys) -> None:
    """Логирует ошибку в консоль и пробрасывает исключение."""
    @log()
    def my_function(x, y):
        return x / y

    with pytest.raises(ZeroDivisionError):
        my_function(1, 0)
    captured = capsys.readouterr()
    expected = "my_function error: division by zero. Inputs: (1, 0), {}"
    assert captured.out.strip() == expected


def test_log_to_file_success(tmp_path) -> None:
    """Логирует успешный вызов в файл."""
    log_file = tmp_path / "mylog.txt"

    @log(filename=str(log_file))
    def my_function(x, y):
        return x + y

    assert my_function(1, 2) == 3
    assert log_file.read_text(encoding="utf-8").strip() == "my_function ok"


def test_log_to_file_error(tmp_path) -> None:
    """Логирует ошибку в файл."""
    log_file = tmp_path / "mylog.txt"

    @log(filename=str(log_file))
    def my_function(x, y):
        return x / y

    with pytest.raises(ZeroDivisionError):
        my_function(1, 0)
    expected = "my_function error: division by zero. Inputs: (1, 0), {}"
    assert log_file.read_text(encoding="utf-8").strip() == expected


def test_log_appends_multiple_calls(tmp_path) -> None:
    """Добавляет записи в файл при нескольких вызовах."""
    log_file = tmp_path / "mylog.txt"

    @log(filename=str(log_file))
    def my_function(x, y):
        return x + y

    my_function(1, 2)
    my_function(3, 4)
    lines = log_file.read_text(encoding="utf-8").splitlines()
    assert lines == ["my_function ok", "my_function ok"]
