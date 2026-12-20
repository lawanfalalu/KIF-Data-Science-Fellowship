from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from data.countries import countries


# Ages
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()

min_age = min(ages)
max_age = max(ages)
ages.extend([min_age, max_age])
ages.sort()

middle = len(ages) // 2
median_age = (ages[middle - 1] + ages[middle]) / 2
average_age = sum(ages) / len(ages)
age_range = max_age - min_age

print('Sorted ages:', ages)
print('Min and max:', min_age, max_age)
print('Median:', median_age)  # 24
print('Average:', average_age)  # 22.75
print('Range:', age_range)  # 7
print(abs(min_age - average_age), abs(max_age - average_age))  # 3.75, 3.25
print(abs(min_age - average_age) > abs(max_age - average_age))  # True


middle = len(countries) // 2
middle_countries = (
    countries[middle - 1:middle + 1]
    if len(countries) % 2 == 0
    else [countries[middle]]
)
print('Middle country/countries:', middle_countries)

split_at = (len(countries) + 1) // 2
first_half = countries[:split_at]  # Gets the extra country if the count is odd
second_half = countries[split_at:]


# Unpack the first three countries; the remaining ones are Scandinavian
country_list = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
china, russia, usa, *scandic_countries = country_list
print(china, russia, usa)
print(scandic_countries)