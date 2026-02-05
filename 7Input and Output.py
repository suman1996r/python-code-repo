
name = input ("Enter your name: ")
age = input ("Enter your age: ")

print(name,age)

"""
1.2 Output to the Console:
The print() function is used to display output to the console. You can use it to display text, variables, or results of expressions.
"""

print("Hello!, "+ name + "! You are " + age + " years old.")

#You can also use f-strings (formatted string literals) for more readable code:

print(f"Hello!, {name}! You are {age} years old.")

#Single-line comments start with #:
# This is a single-line comment
print("Hello, World!")

#Multi-line comments can be written using triple quotes (""" or '''). These are often used to write detailed explanations or temporarily block sections of code:

"""
This is a multi-line comment.
It can span multiple lines.
"""

boys_name = input ("Enter Boys name: ")
boys_age = int(input ("Enter Boys age: "))
girls_name = input ("Enter Girls name: ")
girls_age = int(input ("Enter Girls age: "))

age_diff = boys_age - girls_age


print (boys_name + " loves " + girls_name + ". Age difference is " + str(age_diff))

print (f"{boys_name} loves {girls_name}. Age difference is {age_diff}")

# always we can use ctrl+/ for neglecting multiple lines




