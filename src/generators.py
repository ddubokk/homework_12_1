from collections.abc import Iterator
from typing import Any


def filter_by_currency(transactions: list[dict[str, Any]], currency: str) -> Iterator[dict[str, Any]]:
    """Фильтрует транзакции по заданной валюте и возвращает итератор."""
    for transaction in transactions:
        currency_code = transaction.get("operationAmount", {}).get("currency", {}).get("code")
        if currency_code == currency:
            yield transaction


def transaction_descriptions(transactions: list[dict[str, Any]]) -> Iterator[str]:
    """Генератор, который по очереди возвращает описание каждой транзакции."""
    for transaction in transactions:
        yield str(transaction.get("description", ""))


def card_number_generator(start: int, stop: int) -> Iterator[str]:
    """Генерирует номера банковских карт в формате XXXX XXXX XXXX XXXX в диапазоне от start до stop."""
    for number in range(start, stop + 1):
        number_str = str(number)
        zeros_count = 16 - len(number_str)
        card_str = ("0" * zeros_count) + number_str
        formatted_card = f"{card_str[:4]} {card_str[4:8]} {card_str[8:12]} {card_str[12:]}"
        yield formatted_card
