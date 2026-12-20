total = 0
even_sum = 0
odd_sum = 0
for number in range(101):
    total += number
    if number % 2 == 0:
        even_sum += number
    else:
        odd_sum += number

print(f"The sum of all numbers is {total}.")
print(f"The sum of all evens is {even_sum}. And the sum of all odds is {odd_sum}.")