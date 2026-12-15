import json
from typing import Any


def get_transactions_from_json(file_path: str) -> list[dict[str, Any]]:
    """Принимает путь до JSON-файла и возвращает список словарей с транзакциями."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list):
                return data
            return []
    except (FileNotFoundError, json.JSONDecodeError):
        return []
