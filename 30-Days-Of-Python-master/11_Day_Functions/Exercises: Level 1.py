import cmath
from math import pi
from numbers import Real


def add_two_numbers(number_one, number_two):
    return number_one + number_two


def area_of_circle(radius):
    return pi * radius * radius


def add_all_nums(*numbers):
    if any(not isinstance(number, Real) or isinstance(number, bool) for number in numbers):
        raise TypeError("All arguments must be numbers.")
    return sum(numbers)


def convert_celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def check_season(month):
    if not isinstance(month, str):
        raise TypeError("Month must be a string.")

    month = month.strip().lower()
    seasons = {
        "autumn": {"september", "october", "november"},
        "winter": {"december", "january", "february"},
        "spring": {"march", "april", "may"},
        "summer": {"june", "july", "august"},
    }

    for season, months in seasons.items():
        if month in months:
            return season.title()

    raise ValueError(f"Unknown month: {month!r}")


def calculate_slope(x1, y1, x2, y2):
    return (y2 - y1) / (x2 - x1)


def solve_quadratic_eqn(a, b, c):
    if a == 0:
        raise ValueError("The coefficient a must not be zero.")

    discriminant = b**2 - 4 * a * c
    root = cmath.sqrt(discriminant)
    return (-b + root) / (2 * a), (-b - root) / (2 * a)


def print_list(items):
    for item in items:
        print(item)


def reverse_list(array):
    reversed_array = []
    for index in range(len(array) - 1, -1, -1):
        reversed_array.append(array[index])
    return reversed_array


def capitalize_list_items(items):
    return [item.capitalize() for item in items]


def add_item(items, item):
    updated_items = items.copy()
    updated_items.append(item)
    return updated_items


def remove_item(items, item):
    updated_items = items.copy()
    updated_items.remove(item)
    return updated_items


def sum_of_numbers(number):
    total = 0
    for value in range(1, number + 1):
        total += value
    return total


def sum_of_odds(number):
    total = 0
    for value in range(1, number + 1, 2):
        total += value
    return total


def sum_of_even(number):
    total = 0
    for value in range(2, number + 1, 2):
        total += value
    return total


