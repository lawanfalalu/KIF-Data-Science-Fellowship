import ast
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from data.countries import countries

countries_with_land = []
for country in countries:
    if "land" in country.lower():
        countries_with_land.append(country)

print(countries_with_land)

fruits = ["banana", "orange", "mango", "lemon"]
reversed_fruits = []
for index in range(len(fruits) - 1, -1, -1):
    reversed_fruits.append(fruits[index])

print(reversed_fruits)

countries_data_path = Path(__file__).resolve().parents[1] / "data" / "countries-data.py"
countries_data = ast.literal_eval(countries_data_path.read_text(encoding="utf-8"))

languages = []
for country in countries_data:
    for language in country["languages"]:
        languages.append(language)

language_counts = Counter(languages)
print("Total number of languages:", len(language_counts))
print("Ten most spoken languages:", language_counts.most_common(10))

top_populated_countries = sorted(
    countries_data,
    key=lambda country: country["population"],
    reverse=True,
)[:10]
print("10 most populated countries:")
for country in top_populated_countries:
    print(f"{country['name']}: {country['population']:,}")