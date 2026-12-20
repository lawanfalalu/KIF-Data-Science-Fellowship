numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
negative_and_zero = [number for number in numbers if number <= 0]
print(negative_and_zero)

list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [number for sublist in list_of_lists for number in sublist]
print(flattened_list)

number_powers = [
    (number, *[number**power for power in range(6)])
    for number in range(11)
]
print(number_powers)

countries = [[("Finland", "Helsinki")], [("Sweden", "Stockholm")], [("Norway", "Oslo")]]
countries_with_abbreviations = [
    [country.upper(), country[:3].upper(), city.upper()]
    for country_group in countries
    for country, city in country_group
]
print(countries_with_abbreviations)

country_city_dictionaries = [
    {"country": country.upper(), "city": city.upper()}
    for country_group in countries
    for country, city in country_group
]
print(country_city_dictionaries)

names = [
    [("Asabeneh", "Yetayeh")],
    [("David", "Smith")],
    [("Donald", "Trump")],
    [("Bill", "Gates")],
]
full_names = [
    f"{first_name} {last_name}"
    for name_group in names
    for first_name, last_name in name_group
]
print(full_names)

calculate_slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)
calculate_y_intercept = lambda slope, x, y: y - slope * x