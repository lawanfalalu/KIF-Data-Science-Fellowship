# 1–2. Create and populate dog
dog = {}
dog.update({
    'name': 'Buddy',
    'color': 'brown',
    'breed': 'Labrador',
    'legs': 4,
    'age': 3
})

# 3. Create a student dictionary (replace sample values as needed)
student = {
    'first_name': 'Umar',
    'last_name': 'Bashir Umar',
    'gender': 'Not specified',
    'age': 29,
    'marital_status': False,
    'skills': ['Python', 'Data Analysis'],
    'country': 'Nigeria',
    'city': 'Hadejia',
    'address': 'Your address'
}

# 4–5. Dictionary length and skills type
print(len(student))  # 9
print(student['skills'])
print(type(student['skills']))  # <class 'list'>

# 6. Add skills
student['skills'].extend(['SQL', 'Machine Learning'])

# 7–8. Keys and values as lists
print(list(student.keys()))
print(list(student.values()))

# 9. Convert items to a list of tuples
student_items = list(student.items())
print(student_items)

# 10. Delete an item
del student['address']

# 11. Delete one dictionary
del dog