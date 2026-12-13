import json
from unittest.mock import mock_open, patch

from src.utils import get_transactions_from_json


@patch("builtins.open", new_callable=mock_open, read_data='[{"id": 1, "amount": 100}]')
def test_get_transactions_from_json_valid(mock_file) -> None:
    """Тестирует корректное чтение списка транзакций из валидного JSON-файла."""
    result = get_transactions_from_json("data/operations.json")
    assert result == [{"id": 1, "amount": 100}]
    mock_file.assert_called_once_with("data/operations.json", "r", encoding="utf-8")


@patch("builtins.open", new_callable=mock_open, read_data='{"not_a_list": 123}')
def test_get_transactions_from_json_not_list(mock_file) -> None:
    """Тестирует возврат пустого списка, если корневой элемент в JSON — не список."""
    assert get_transactions_from_json("data/operations.json") == []


@patch("builtins.open", new_callable=mock_open, read_data="")
def test_get_transactions_from_json_empty_file(mock_file) -> None:
    """Тестирует возврат пустого списка при попытке прочитать пустой файл."""
    assert get_transactions_from_json("data/operations.json") == []


@patch("builtins.open", side_effect=FileNotFoundError)
def test_get_transactions_from_json_file_not_found(mock_file) -> None:
    """Тестирует возврат пустого списка, если указанный файл не найден."""
    assert get_transactions_from_json("non_existent.json") == []


@patch("builtins.open", new_callable=mock_open, read_data="{invalid json}")
def test_get_transactions_from_json_decode_error(mock_file) -> None:
    """Тестирует возврат пустого списка при синтаксической ошибке (JSONDecodeError) в файле."""
    with patch("json.load", side_effect=json.JSONDecodeError("Expecting value", "", 0)):
        assert get_transactions_from_json("bad.json") == []
