import random
import string


def random_user_id():
    characters = string.ascii_lowercase + string.digits
    return "".join(random.choices(characters, k=6))


def user_id_gen_by_user():
    number_of_characters = int(input("Number of characters per ID: "))
    number_of_ids = int(input("Number of IDs: "))
    if number_of_characters <= 0 or number_of_ids <= 0:
        raise ValueError("The number of characters and IDs must be positive.")

    characters = string.ascii_letters + string.digits
    user_ids = [
        "".join(random.choices(characters, k=number_of_characters))
        for _ in range(number_of_ids)
    ]
    return "\n".join(user_ids)


def rgb_color_gen():
    red, green, blue = (random.randint(0, 255) for _ in range(3))
    return f"rgb({red},{green},{blue})"