for number in range(11):
    print(number)

number = 0
while number <= 10:
    print(number)
    number += 1

for number in range(10, -1, -1):
    print(number)

number = 10
while number >= 0:
    print(number)
    number -= 1

for row in range(1, 8):
    print("#" * row)

for row in range(8):
    for column in range(8):
        print("#", end=" " if column < 7 else "")
    print()

for number in range(11):
    print(f"{number} x {number} = {number * number}")

languages = ["Python", "Numpy", "Pandas", "Django", "Flask"]
for language in languages:
    print(language)

for number in range(0, 101, 2):
    print(number)

for number in range(1, 101, 2):
    print(number)

    