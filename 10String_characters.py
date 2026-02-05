name = "My name is Suman, I am from Hoskote"

print(len(name))

# Accessing string characters concept
# Example - In above variable (name) - My name is Suman (position starts from '1' i.e., 'M'='1' position) and (index starts from '0' i.e., 'M'='0' index) 
# always we need to consider index value while accessing string characters.

print(name[12])

#slicing methodologies

print(name[4:24])
print(name[:24])
print(name[23:])

# while access from backward (it will be calculated from -1. -2, -3 as a index from backward)

print(name[-2])

# skipping characters in middle [start:end:step/skip]

# Example 1 (skipping 1 characters in between, so need to give value '2' = after 1st character it will consider 3rd character here)

print(name[::2])
print(name[::4])
print(name[2:25:2])