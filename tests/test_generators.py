"""Тесты для функций-генераторов модуля generators."""

import pytest

from src.generators import (card_number_generator, filter_by_currency,
                            transaction_descriptions)


class TestFilterByCurrency:
    """Тесты функции filter_by_currency."""

    def test_matching_currency_only(self, generator_transactions) -> None:
        """Фильтрует транзакции по заданной валюте."""
        result = list(filter_by_currency(generator_transactions, "USD"))
        assert len(result) == 3
        for transaction in result:
            assert transaction["operationAmount"]["currency"]["code"] == "USD"

    def test_returns_iterator(self, generator_transactions) -> None:
        """Функция возвращает итератор."""
        currency_filter = filter_by_currency(generator_transactions, "USD")
        assert iter(currency_filter) is currency_filter

    def test_next_returns_in_order(self, generator_transactions) -> None:
        """Итератор поочередно выдает нужные транзакции."""
        currency_filter = filter_by_currency(generator_transactions, "USD")
        assert next(currency_filter)["id"] == 939719570
        assert next(currency_filter)["id"] == 142264268

    def test_no_matching_currency(self, generator_transactions) -> None:
        """Пустой результат, если транзакций в валюте нет."""
        assert list(filter_by_currency(generator_transactions, "EUR")) == []

    def test_empty_list(self) -> None:
        """Пустой список не вызывает ошибку."""
        assert list(filter_by_currency([], "USD")) == []

    def test_transaction_without_currency_field(self) -> None:
        """Транзакция без поля валюты не вызывает ошибку."""
        no_currency = [{"id": 1, "description": "Без валюты"}]
        assert list(filter_by_currency(no_currency, "USD")) == []


class TestTransactionDescriptions:
    """Тесты генератора transaction_descriptions."""

    def test_descriptions_in_order(self, generator_transactions) -> None:
        """Возвращает корректные описания для каждой транзакции."""
        descriptions = transaction_descriptions(generator_transactions)
        assert list(descriptions) == [
            "Перевод организации",
            "Перевод со счета на счет",
            "Перевод со счета на счет",
            "Перевод с карты на карту",
            "Перевод организации",
        ]

    def test_empty_list(self) -> None:
        """Пустой список не вызывает ошибку."""
        assert list(transaction_descriptions([])) == []

    def test_single_transaction(self) -> None:
        """Работает с одной транзакцией."""
        single_transaction = [{"description": "Перевод организации"}]
        result = list(transaction_descriptions(single_transaction))
        assert result == ["Перевод организации"]

    @pytest.mark.parametrize("count", [1, 3, 5])
    def test_different_amounts(self, generator_transactions, count) -> None:
        """Корректно работает с различным количеством транзакций."""
        descriptions = transaction_descriptions(generator_transactions)
        result = [next(descriptions) for _ in range(count)]
        assert len(result) == count


class TestCardNumberGenerator:
    """Тесты генератора card_number_generator."""

    @pytest.mark.parametrize(
        "start, stop, expected",
        [
            (1, 1, ["0000 0000 0000 0001"]),
            (
                1,
                5,
                [
                    "0000 0000 0000 0001",
                    "0000 0000 0000 0002",
                    "0000 0000 0000 0003",
                    "0000 0000 0000 0004",
                    "0000 0000 0000 0005",
                ],
            ),
            (9999999999999999, 9999999999999999, ["9999 9999 9999 9999"]),
        ],
    )
    def test_generates_range(self, start, stop, expected) -> None:
        """Выдает правильные номера карт в заданном диапазоне."""
        assert list(card_number_generator(start, stop)) == expected

    def test_formatting(self) -> None:
        """Формат номера карты XXXX XXXX XXXX XXXX."""
        card = next(card_number_generator(1, 1))
        assert card.count(" ") == 3
        assert all(len(part) == 4 for part in card.split(" "))
        assert card.replace(" ", "").isdigit()

    def test_stop_included(self) -> None:
        """Конечное значение диапазона включено."""
        result = list(card_number_generator(1, 3))
        assert result[-1] == "0000 0000 0000 0003"

    def test_generator_exhausts(self) -> None:
        """Генератор корректно завершается после конца диапазона."""
        cards = card_number_generator(1, 2)
        next(cards)
        next(cards)
        with pytest.raises(StopIteration):
            next(cards)
