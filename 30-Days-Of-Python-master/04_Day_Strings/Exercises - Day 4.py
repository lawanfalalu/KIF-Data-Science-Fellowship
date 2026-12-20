'Thirty' + ' ' + 'Days' + ' ' + 'Of' + ' ' + 'Python'
# 'Thirty Days Of Python'

'Coding' + ' ' + 'For' + ' ' + 'All'
# 'Coding For All'

company = 'Coding For All'
print(company)

len(company) 
print(len(company))
company.upper() 
company.lower()
company.capitalize()
company.title()
company.swapcase()
print(company)

text = 'Coding For All'
first_word = text[:6]
print(first_word)

text = 'Coding For All'
print(text.find('Coding') != -1)  # True

'Coding For All'.replace('Coding', 'Python')
# 'Python For All'

'Python for Everyone'.replace('Everyone', 'All')
# 'Python for All'
print('Python for Everyone'.replace('Everyone', 'All'))  # 'Python for All'

'Coding For All'.split(' ')
# ['Coding', 'For', 'All']

'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'.split(', ')
# ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

'Coding For All'[0]  # 'C'

len('Coding For All') - 1  # 13

'Coding For All'[10]  # ' '
print('Coding For All'[10])  # ' '

name = 'Python For Everyone'
acronym = ''.join(word[0] for word in name.split())
print(acronym)  # PFE

name = 'Coding For All'
acronym = ''.join(word[0] for word in name.split())
print(acronym)  # CFA

'Coding For All'.index('F')  # 7

'Coding For All People'.rfind('l')  # 19

sentence = 'You cannot end a sentence with because because because is a conjunction'
sentence.find('because')  # 31

sentence = 'You cannot end a sentence with because because because is a conjunction'
sentence.rindex('because')  # 47

sentence = 'You cannot end a sentence with because because because is a conjunction'
sentence[31:54]  # 'because because because'

sentence = 'You cannot end a sentence with because because because is a conjunction'
start = sentence.find('because')
end = sentence.rfind('because') + len('because')

sentence[start:end]  # 'because because because'

'Coding For All'.startswith('Coding')  # True

'Coding For All'.endswith('coding')  # False

'30DaysOfPython'.isidentifier()      # False
'thirty_days_of_python'.isidentifier()  # True'30DaysOfPython'.isidentifier()      # False
'thirty_days_of_python'.isidentifier()  # True

libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
'# '.join(libraries)
# 'Django# Flask# Bottle# Pyramid# Falcon'

print('I am enjoying this challenge.\nI just wonder what is next.')

print('Name\tAge\tCountry\tCity')
print('Umar\t29\tNigeria\tHadejia')

radius = 10
area = 3.14 * radius ** 2

print('The area of a circle with radius {} is {} meters squared.'.format(radius, area))

a, b = 8, 6

print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a, b, a * b))
print('{} / {} = {:.2f}'.format(a, b, a / b))
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))