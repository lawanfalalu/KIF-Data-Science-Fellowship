"""map transforms each item, filter selects matching items, and reduce combines
items into one result. A higher-order function accepts or returns a function;
a closure retains variables from its enclosing scope; a decorator wraps a
function to extend or change its behavior.
"""

from functools import reduce
from pathlib import Path
import sys


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from data.countries import countries as all_countries


countries = ["Estonia", "Finland", "Sweden", "Denmark", "Norway", "Iceland"]
names = ["Asabeneh", "Lidiya", "Ermias", "Abraham"]
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def to_uppercase(value):
    return value.upper()


def is_even(number):
    return number % 2 == 0


def add_numbers(total, number):
    return total + number


uppercase_countries = list(map(to_uppercase, countries))
even_numbers = list(filter(is_even, numbers))
numbers_total = reduce(add_numbers, numbers)
print(uppercase_countries)
print(even_numbers)
print(numbers_total)

for country in countries:
    print(country)

for name in names:
    print(name)

for number in numbers:
    print(number)

uppercase_countries = list(map(to_uppercase, countries))
squared_numbers = list(map(lambda number: number**2, numbers))
uppercase_names = list(map(to_uppercase, names))

countries_with_land = list(filter(lambda country: "land" in country.lower(), countries))
countries_with_six_characters = list(filter(lambda country: len(country) == 6, countries))
countries_with_at_least_six_characters = list(
    filter(lambda country: len(country) >= 6, countries)
)
countries_starting_with_e = list(filter(lambda country: country.startswith("E"), countries))

chained_result = reduce(
    add_numbers,
    filter(is_even, map(lambda number: number**2, numbers)),
)


def get_string_lists(items):
    return list(filter(lambda item: isinstance(item, str), items))


numbers_sum = reduce(add_numbers, numbers)
countries_prefix = reduce(lambda sentence, country: f"{sentence}, {country}", countries[:-1])
countries_sentence = (
    f"{countries_prefix}, and {countries[-1]} are north European countries"
)


def categorize_countries(pattern):
    if not isinstance(pattern, str):
        raise TypeError("pattern must be a string.")
    pattern = pattern.lower()
    return [
        country
        for country in all_countries
        if pattern in country.lower()
    ]


def count_countries_by_first_letter():
    initials = sorted({country[0].upper() for country in all_countries if country})
    return {
        initial: sum(country.upper().startswith(initial) for country in all_countries)
        for initial in initials
    }


def get_first_ten_countries():
    return all_countries[:10]


def get_last_ten_countries():
    return all_countries[-10:]
    