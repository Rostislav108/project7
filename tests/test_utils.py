"""Тесты функций модуля utils."""

import json

from src.utils import read_transactions


def test_read_valid_file(tmp_path) -> None:
    """Возвращает список транзакций из корректного файла."""
    file_path = tmp_path / "operations.json"
    transactions = [{"id": 1, "description": "Перевод"}]
    file_path.write_text(json.dumps(transactions), encoding="utf-8")
    assert read_transactions(str(file_path)) == transactions


def test_read_empty_file(tmp_path) -> None:
    """Возвращает пустой список для пустого файла."""
    file_path = tmp_path / "operations.json"
    file_path.write_text("", encoding="utf-8")
    assert read_transactions(str(file_path)) == []


def test_read_not_a_list(tmp_path) -> None:
    """Возвращает пустой список, если в файле не список."""
    file_path = tmp_path / "operations.json"
    file_path.write_text('{"id": 1}', encoding="utf-8")
    assert read_transactions(str(file_path)) == []


def test_read_invalid_json(tmp_path) -> None:
    """Возвращает пустой список, если файл содержит некорректный JSON."""
    file_path = tmp_path / "operations.json"
    file_path.write_text("not a json", encoding="utf-8")
    assert read_transactions(str(file_path)) == []


def test_read_missing_file() -> None:
    """Возвращает пустой список, если файл не найден."""
    assert read_transactions("missing.json") == []
