import ast
from collections import Counter
from pathlib import Path


data_path = Path(__file__).resolve().parents[1] / "data" / "countries-data.py"
countries_data = ast.literal_eval(data_path.read_text(encoding="utf-8"))

countries_by_name = sorted(countries_data, key=lambda country: country["name"].casefold())
countries_by_capital = sorted(
    countries_data,
    key=lambda country: country["capital"].casefold(),
)
countries_by_population = sorted(
    countries_data,
    key=lambda country: country["population"],
)

language_counts = Counter(
    language
    for country in countries_data
    for language in country["languages"]
)
top_ten_languages = language_counts.most_common(10)
top_ten_populated_countries = sorted(
    countries_data,
    key=lambda country: country["population"],
    reverse=True,
)[:10]

print("First ten countries by name:", [country["name"] for country in countries_by_name[:10]])
print(
    "First ten countries by capital:",
    [country["name"] for country in countries_by_capital[:10]],
)
print(
    "Ten countries with the smallest populations:",
    [(country["name"], country["population"]) for country in countries_by_population[:10]],
)
print("Ten most spoken languages by number of countries:", top_ten_languages)
print(
    "Ten most populated countries:",
    [(country["name"], country["population"]) for country in top_ten_populated_countries],
)