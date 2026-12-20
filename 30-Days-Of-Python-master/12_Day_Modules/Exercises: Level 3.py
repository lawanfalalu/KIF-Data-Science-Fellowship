import random


def shuffle_list(items):
    shuffled_items = list(items)
    random.shuffle(shuffled_items)
    return shuffled_items


def generate_unique_random_numbers():
    return random.sample(range(10), 7)