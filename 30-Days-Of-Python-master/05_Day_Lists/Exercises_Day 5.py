# 1. Empty list
empty_list = []

# 2. A list with more than 5 items
items = ['apple', 'banana', 'cherry', 'date', 'elderberry', 'fig', 'grape']

# 3. Length of the list
print(len(items))  # 7

# 4. First, middle, and last items
print(items[0], items[len(items) // 2], items[-1])

# 5. Replace the height with your own
mixed_data_types = ['Umar Bashir Umar', 29, 'your height', False, 'Hadejia, Nigeria']

it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

print(it_companies)
print(len(it_companies))
print(it_companies[0], it_companies[len(it_companies) // 2], it_companies[-1])

it_companies[0] = 'Meta'
print(it_companies)

it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# 1–3. Add, insert in the middle, and uppercase a company (not IBM)
it_companies.append('Salesforce')
it_companies.insert(len(it_companies) // 2, 'Tesla')
it_companies[it_companies.index('Google')] = 'GOOGLE'

# 4–5. Join the list and check whether a company exists
print('#;  '.join(it_companies))
print('Apple' in it_companies)

# 6–7. Sort and reverse into descending order
it_companies.sort()
it_companies.reverse()
print(it_companies)

# 8–10. Slice the first three, last three, and middle company/companies
print(it_companies[:3])
print(it_companies[-3:])

middle_start = (len(it_companies) - 1) // 2
middle_count = 1 if len(it_companies) % 2 else 2
print(it_companies[middle_start:middle_start + middle_count])

# 11–13. Remove the first, middle, and last company
it_companies.pop(0)

middle_start = (len(it_companies) - 1) // 2
middle_count = 1 if len(it_companies) % 2 else 2
del it_companies[middle_start:middle_start + middle_count]

it_companies.pop()

# 14–15. Remove all companies, then delete the list
it_companies.clear()
del it_companies

# 16. Join the front-end and back-end lists
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node', 'Express', 'MongoDB']
full_stack = front_end + back_end
print(full_stack)

joined_list = front_end + back_end
full_stack = joined_list.copy()

redux_index = full_stack.index('Redux')
full_stack[redux_index + 1:redux_index + 1] = ['Python', 'SQL']

print(full_stack)

