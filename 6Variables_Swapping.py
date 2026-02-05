a = 10
b = 3

print(a-b) # Output: 7

# Swapping the values of a and b (One method)
a,b = b,a

print(a-b) # Output: -7

# Swapping the values of a and b with using a temporary variable
temp = a
a = b
b = temp

print(a-b) # Output: -7
'''
The output will be -7 because the values of a and b have been swapped.
The value of a is 3 and the value of b is 10.
'''

# Swapping the values of a and b without using a temporary variable
a = a + b
b = a - b 
a = a - b

print(a-b) # Output: -7
# The output will be -7 because the values of a and b have been swapped.
# The value of a is 3 and the value of b is 10.