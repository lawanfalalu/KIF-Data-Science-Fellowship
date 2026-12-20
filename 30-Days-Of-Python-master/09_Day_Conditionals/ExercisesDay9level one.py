age = int(input('Enter your age: '))

if age >= 18:
    print('You are old enough to drive.')
else:
    years_to_wait = 18 - age
    print(f'You need {years_to_wait} more years to learn to drive.')