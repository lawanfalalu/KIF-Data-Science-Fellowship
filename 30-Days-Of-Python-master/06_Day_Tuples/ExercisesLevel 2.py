# 1. Unpack siblings and parents
siblings = ('Yusuf', 'Omar', 'Aisha', 'Mariam')
family_members = siblings + ('Father', 'Mother')
siblings, father, mother = family_members[:-2], family_members[-2], family_members[-1]

# 2. Join the food tuples
fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot')
animal_products = ('milk', 'meat', 'butter', 'yoghurt')
food_stuff_tp = fruits + vegetables + animal_products

# 3. Convert the tuple to a list
food_stuff_lt = list(food_stuff_tp)

# 4. Get the middle item(s)
middle = len(food_stuff_lt) // 2
middle_items = (
    food_stuff_lt[middle:middle + 1]
    if len(food_stuff_lt) % 2
    else food_stuff_lt[middle - 1:middle + 1]
)
print(middle_items)

# 5. Get the first and last three items
print(food_stuff_lt[:3])
print(food_stuff_lt[-3:])

# 6. Delete the tuple
del food_stuff_tp

# 7. Check Nordic countries
nordic_countries = ('Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)  # False
print('Iceland' in nordic_countries)  # True
