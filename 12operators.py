# Operators on Python
# 1. Arithmetic Operators

a = 100 # print(a) # Output: 10
a += 5 # print(a) # Output: 15
a -= 2 # print(a) # Output: 13
a *= 3 # print(a) # Output: 39
a /= 5 # print(a) # Output: 7.8
a //= 2 # print(a) # Output: 3.0
a %= 3 # print(a) # Output: 0.0
a **= 10 # print(a) # Output: 0.0

print(a)

# 2. Comparison Operators

a = 10
b = 20
print(a == b) # Output: False
print(a != b) # Output: True
print(a > b) # Output: False
print(a < b) # Output: True
print(a >= b) # Output: False
print(a <= b) # Output: True

# 3. Logical Operators
x = 5
y = 10
z = 15

# Logical AND
print(x < y and y < z) # Output: True
print(x > y and y < z) # Output: False

# Logical OR
print(x < y or y > z) # Output: True
print(x > y or y > z) # Output: False

# Logical NOT
print(not (x < y)) # Output: False
print(not (x > y)) # Output: True

# 4. Bitwise Operators
# Commonly used bitwise operators include AND (&), OR (|), XOR (^), NOT (~), left shift (<<), and right shift (>>).

a = 10 # Binary: 1010
b = 4 # Binary: 0100
# Bitwise AND
print(a & b) # Output: 0 (Binary: 0000)

# Bitwise OR
print(a | b) # Output: 14 (Binary: 1110)

# Bitwise NOT
print(a ^ b) # Output: 14 (Binary: 1110)

# 5. Membership Operators
my_list = [1, 2, 3, 4, 5]
print(3 in my_list) # Output: True
print(6 not in my_list) # Output: True
print(3 not in my_list) # Output: False
print(6 in my_list) # Output: False

#Homework
#1. logical operators - both numbers are greater than 10(using and)

a = 19
b = 12

print(a > 10 and b > 10) # Output: False
print(a > 10 or b > 10) # Output: True
print(not (a > 10)) # Output: False
print(not (a < 10)) # Output: True

#2. Comparison Operator Challenge: Create a Python program that asks the user for their age and prints:
age = int(16)

# Condition 1: Check if age is greater than or equal to 18
if age >= 18:
    print("You are an adult.")
# Condition 2: Check if age is less than 18
elif age < 18:
    print("You are a minor.")


#3. Membership Operator Exercise: Write a Python program that:

name = "Suman Gowda"

print("s" in name) # Output: True
print("Suman" in name) # Output: True
print("z" in name) # Output: False
print("Gowda" not in name) # Output: False
print("s" not in name) # Output: False

#4. Bitwise Operator Task: Given two integers, write a Python program that:

a = 10 # Binary: 1010
b = 24 # Binary: 11000

print(a & b) # Output: 8 (Binary: 1000)
print(a | b) # Output: 26 (Binary: 11010)
print(a ^ b) # Output: 18 (Binary: 10010)

#Shifts the bits of a two positions to the left (a << 2).
print(a << 2) # Output: 40 (Binary: 101000)
#Shifts the bits of a two positions to the right (a >> 2).
print(a >> 2) # Output: 2 (Binary: 10)
#Shifts the bits of b two positions to the left (b << 2).
print(b << 2) # Output: 96 (Binary: 1100000)
#Shifts the bits of b two positions to the right (b >> 2).
print(b >> 2) # Output: 6 (Binary: 110)




