# 1. Basic Print Statement

# Write a Python program to print the following message:
# Hello, Welcome to Python Programming

print('Hello, welcome to python programming')


# 2. Printing Multiple Lines

# Write a Python program to print:
# Name: Rahul
# Age: 20
# City: Mumbai

print("Name: Rahul")
print("Age: 20")
print("City: Mumbai")

# 3. Using Variables
# Question:
# Create variables:
# name
# age
# city
# Assign values and print them using print().


name = "Rahul"
age = 20
city = "Mumbai"

print("My name is", name)
print("I am", age, "years old")
print("I live in", city)


# 4. Printing Variables in One Line
# Question:
# Create two variables:
# num1 = 10
# num2 = 20

num1=10
num2=20

print('the numbers are',num1,'and',num2)


# 5. Variable Addition
# Question:
# Create two variables a = 5 and b = 7.
# Print the result:

a=5
b=7

print('the sum is',a+b)


# 6. Swap Variable Values
# Question:
# Create two variables:
# x = 10
# y = 20
# Swap their values and print:


x=10
y=20

print('x=',y)
print('y=',x)


# 7. Print Different Data Types
# Question:
# Create variables for:
# a string (name)
# an integer (age)
# a float (height)
# a boolean (student)
# Print all of them.


name='swapnil'
age=23
height=22.3
student=True

print(type(name))
print(type(age))
print(type(height))
print(type(student))



# 8. Using sep in Print
# Question:
# Print the numbers 10, 20, 30, 40 separated by -.

print(10, 20, 30, 40, sep="-")


# 9. Using end in Print
# Question:
# Print the following in one line:
# Python is fun and powerful
# Using multiple print() statements.

print("Python is fun", end=" ")
print("and powerful")


# 10. Create a Simple Student Profile
# Question:
# Create variables:
# name
# roll_no
# course
# marks
# Print a formatted output like:
# Student Profile
# Name: Rahul
# Roll No: 101
# Course: BCA
# Marks: 85


name = "Rahul"
roll_no = 101
course = "BCA"
marks = 85

print("Student Profile")
print("Name:", name)
print("Roll No:", roll_no)
print("Course:", course)
print("Marks:", marks)


# Create a variable name and store your name in it. Print the variable.

name = "Rahul"
print(name)


# Print age and height in one line

age = 18
height = 5.9

print(age, height)


# Print sum of three variables

a = 5
b = 10
c = 15

print(a + b + c)


# Swap values again

x = 10
y = 20

x, y = y, x

print("x =", x)
print("y =", y)


# 2. Variable Type Checking

a = 10
b = 3.14
c = "Python"

print(type(a))
print(type(b))
print(type(c))


# Print type of num

num = "50"

print(type(num))


# 3. Type Casting Basics

x = "25"
print(int(x))

y = 10
print(float(y))

z = 9.8
print(int(z))

n = 100
m = str(n)

print(type(m))


# 4. User Input + Type Casting

age = int(input("Enter your age: "))
print("Your age is", age)


# Sum of two numbers

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Output:", num1 + num2)


# Decimal number to integer

decimal_num = float(input("Enter decimal number: "))

print(int(decimal_num))


# 5. Mixed Variable + Casting Problems

a = "10"
b = 5

print(int(a) + b)


# Fixing the error

age = int(input("Enter age: "))
print(age + 5)


# Predict the output

x = 5
y = 2

z = float(x) / y

print(z)


# 6. Small Challenge Questions

# Convert input into float and print type

num = float(input("Enter a number: "))

print(type(num))


# Convert "45.6" into float and integer

x = "45.6"

y = float(x)

print(y)

print(int(y))


# Add two string numbers

a = "20"
b = "30"

print(int(a) + int(b))


# Predict output

x = "5"
y = "3"

print(x + y)

