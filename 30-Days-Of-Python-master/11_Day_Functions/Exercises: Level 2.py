from collections import Counter
from math import sqrt
from numbers import Real


def evens_and_odds(number):
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("number must be a positive integer.")
    if number <= 0:
        raise ValueError("number must be a positive integer.")

    even_count = 0
    odd_count = 0
    for value in range(number + 1):
        if value % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return even_count, odd_count


def factorial(number):
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("number must be a non-negative integer.")
    if number < 0:
        raise ValueError("number must be a non-negative integer.")

    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


def is_empty(value):
    try:
        return len(value) == 0
    except TypeError as error:
        raise TypeError("value must be a sized object.") from error


def _numeric_values(values):
    if isinstance(values, (str, bytes)):
        raise TypeError("values must be an iterable of numbers.")
    try:
        values = list(values)
    except TypeError as error:
        raise TypeError("values must be an iterable of numbers.") from error
    if not values:
        raise ValueError("values must not be empty.")
    if any(not isinstance(value, Real) or isinstance(value, bool) for value in values):
        raise TypeError("all values must be numbers.")
    return values


def calculate_mean(values):
    values = _numeric_values(values)
    return sum(values) / len(values)


def calculate_median(values):
    values = sorted(_numeric_values(values))
    middle = len(values) // 2
    if len(values) % 2:
        return values[middle]
    return (values[middle - 1] + values[middle]) / 2


def calculate_mode(values):
    values = _numeric_values(values)
    return Counter(values).most_common(1)[0][0]


def calculate_range(values):
    values = _numeric_values(values)
    return max(values) - min(values)


def calculate_variance(values):
    values = _numeric_values(values)
    mean = sum(values) / len(values)
    return sum((value - mean) ** 2 for value in values) / len(values)


def calculate_std(values):
    return sqrt(calculate_variance(values))


def greet(name="Guest"):
    print(f"Hello, {name}!")


def show_args(**kwargs):
    for name, value in kwargs.items():
        print(f"{name}: {value}")

    