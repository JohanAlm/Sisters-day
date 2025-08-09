# displaying output
print("Hello World")
print('''\nTwinkle twinkle little stars
How i wonder what you are
Up above the world so high
Like a wonder in the sky''')

#variables and constants
a = 780
b = 100
print("The value of a is",a)
print("The value of b is",b)
print("The sum of a and b is ",a+b)

a = "John"
b = "Almeida"
print("The concatenation of a and b is",a+b)

a = 103.2
b = 900.2
print("The value of a is",a)
print("The value of a is",b)
print("The sum of a and b is ",a+b)

a,b,c = 10.21,23,"lame"
print("The values of a and b are",a,b,c)

CONSTANT = 10
print("The value of a is",CONSTANT)

# data types
Success = False
print(Success)

#type conversions

a = 192.23
print(int(a))
print(complex(a))
print(str(a))
print(bool(a))

#type of
a = None
b = 100.232
print(type(a))
print(type(b))

a = 10
b = 9.232
c = "J"
h = "Almeida"
i = 2+4j
j = None
k = False
m = True

#Basic I/O statements
name = input("Enter your name: ")
print(name)

integer = int(input("Enter your number: "))
print(integer)

decimal = float(input("Enter your decimal: "))
print(decimal)

complex_no = complex(input("Enter your complex number: "))
print(complex_no)

binary_no = bin(integer)
print("Binary number is",binary_no)

octal_no = oct(integer)
print("Octal number is",octal_no)

hexadecimal = hex(integer)
print("Hexadecimal number is",hexadecimal)

#conditionals
age = int(input("Enter your age: "))
if age>=18:
    print("You are eligible for driving/riding")

else:
    print("You are not eligible for driving/riding")


user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))
user_average_marks = float(input("Enter your average of marks: "))
user_grade= input("Enter your Grade: ")

success = False

if user_average_marks >= 90 and user_grade == 'A':
    success = True
    print(f"The student {user_name} aged {user_age} has successfully merited the first place")

#PROGRAMS TO PRACTICE THE BASICS

#swapping of two numbers without a third variable
a = 100
b = 200
print(f"The value of a before swapping is",a)
print(f"The value of b before swapping is",b)

a,b=b,a
print(f"The value of a after swapping is",a)
print(f"The value of b after swapping is",b)

#Greatest of three numbers
a = 932
b = 653
c = 342

if a>b and a>c:
    print(f"The value {a} is greater than the value {b} and {c}")

elif b>a and b>c:
    print(f"The value {b} is greater than the value {a} and {c}")

else:
    print(f"The value of {c} is greater than the value {b} and {a}")


year = int(input("Enter your year: "))

if year%4 and year%400==0 and year!=100:
    print(f"The year {year} is a leap year")

else:
    print(f"The year {year} is not a leap year")


