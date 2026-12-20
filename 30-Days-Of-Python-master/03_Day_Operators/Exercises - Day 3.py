age=29
float=67.6
complex=4-4j

input_base=int(input("Enter base: "))
input_height=int(input("Enter height: "))
area_of_triangle=0.5*input_base*input_height
print("Area of triangle is: ", area_of_triangle)

input_side_a=int(input("Enter side a: "))
input_side_b=int(input("Enter side b: "))
input_side_c=int(input("Enter side c: "))
perimeter_of_triangle=input_side_a+input_side_b+input_side_c
print("Perimeter of triangle is: ", perimeter_of_triangle)

input_length=int(input("Enter length: "))
input_width=int(input("Enter width: "))
area_of_rectangle=input_length*input_width
print("Area of rectangle is: ", area_of_rectangle)

radio=int(input("Enter radio: "))
area_of_circle=3.14*radio**2
print("Area of circle is: ", area_of_circle)

slope=int(input("Enter slope: "))
print("Slope is: ", slope)

for x in [0, -2, -3, 1]:
    y = x**2 + 6*x + 9
    print(x, y)

len('python')  
len('dragon')  

len('python') != len('dragon')

'on' in 'python' and 'on' in 'dragon'  
'jargon' in 'I hope this course is not full of jargon'
'on' not in 'dragon' and 'on' not in 'python'

length = len('python')  
length_as_float = float(length) 
length_as_string = str(length_as_float) 

number = 8
number % 2 == 0 

7 // 3 == int(2.7) 
type('10') == type(10) 

int(float('9.8')) == 10 


hours = float(input('Enter hours worked: '))
rate_per_hour = float(input('Enter rate per hour: '))

#Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
pay = hours * rate_per_hour
print('Pay:', pay)

#Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live. Assume a person can live hundred years
years = float(input('Enter number of years (100 for the assumed lifespan): '))
seconds = years * 365 * 24 * 60 * 60

print(f'{years:g} years is approximately {seconds:,.0f} seconds.')

#Write a Python script that displays the following table
for n in range(1, 6):
    print(n, 1, n, n**2, n**3)
    