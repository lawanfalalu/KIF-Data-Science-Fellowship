import ast
from collections import Counter
from pathlib import Path
import keyword
import math


def is_prime(number):
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("number must be an integer.")
    if number < 2:
        return False
    for divisor in range(2, math.isqrt(number) + 1):
        if number % divisor == 0:
            return False
    return True


def all_items_unique(items):
    seen = []
    for item in items:
        if item in seen:
            return False
        seen.append(item)
    return True


def all_items_same_type(items):
    items = list(items)
    return not items or all(type(item) is type(items[0]) for item in items[1:])


def is_valid_variable(name):
    return isinstance(name, str) and name.isidentifier() and not keyword.iskeyword(name)


def _load_countries_data():
    data_path = Path(__file__).resolve().parents[1] / "data" / "countries-data.py"
    return ast.literal_eval(data_path.read_text(encoding="utf-8"))


def _validate_top_count(top):
    if isinstance(top, bool) or top not in (10, 20):
        raise ValueError("top must be either 10 or 20.")


def most_spoken_languages(top=10):
    _validate_top_count(top)
    language_counts = Counter(
        language
        for country in _load_countries_data()
        for language in country["languages"]
    )
    return language_counts.most_common(top)


def most_populated_countries(top=10):
    _validate_top_count(top)
    countries_data = _load_countries_data()
    countries_by_population = sorted(
        countries_data,
        key=lambda country: country["population"],
        reverse=True,
    )
    return [
        (country["name"], country["population"])
        for country in countries_by_population[:top]
    ]