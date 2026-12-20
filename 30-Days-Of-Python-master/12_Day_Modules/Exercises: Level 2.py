import random


def _validate_color_count(number_of_colors):
    if isinstance(number_of_colors, bool) or not isinstance(number_of_colors, int):
        raise TypeError("number_of_colors must be an integer.")
    if number_of_colors < 0:
        raise ValueError("number_of_colors must not be negative.")


def list_of_hexa_colors(number_of_colors):
    _validate_color_count(number_of_colors)
    hexadecimal_digits = "0123456789abcdef"
    return [
        "#" + "".join(random.choices(hexadecimal_digits, k=6))
        for _ in range(number_of_colors)
    ]


def list_of_rgb_colors(number_of_colors):
    _validate_color_count(number_of_colors)
    return [
        f"rgb({random.randint(0, 255)},{random.randint(0, 255)},{random.randint(0, 255)})"
        for _ in range(number_of_colors)
    ]


def generate_colors(color_type, number_of_colors):
    if not isinstance(color_type, str):
        raise TypeError("color_type must be 'hexa' or 'rgb'.")
    color_type = color_type.lower()
    if color_type == "hexa":
        return list_of_hexa_colors(number_of_colors)
    if color_type == "rgb":
        return list_of_rgb_colors(number_of_colors)
    raise ValueError("color_type must be 'hexa' or 'rgb'.")