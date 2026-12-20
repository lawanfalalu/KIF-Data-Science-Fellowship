it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}

# 1. Find the number of companies
print(len(it_companies))

# 2. Add one company
it_companies.add('Twitter')

# 3. Add multiple companies
it_companies.update({'Netflix', 'Salesforce', 'Adobe'})

# 4. Remove a company that exists
it_companies.remove('IBM')
