name = "Suman Gowda"
message = "Warning! "

# upper(): Converts a string to uppercase.
print(name.upper())
print(message.upper())

#lower(): Converts a string to lowercase.
print(name.lower())
print(message.lower())

#strip(): Removes leading and trailing spaces from a string.
print(name.strip()*2)
print(message.strip()*2)

#replace(old, new): Replaces a substring with another string.
print(name.replace("Gowda", "Kumar"))
print(message.replace("Warning", "Error"))

#need to addget (single codes or double codes) in output

#Example 1 (Getting double codes in output)
single_and_double_codes_string = "My name is 'SUMAN'"

#Example 2 (Getting single codes in output)
single_and_double_codes_string = 'My name is "SUMAN"'

# #Example 3 (Need to get codes in two lines by using triple codes ('''/"""))
# single_and_double_codes_string = '''My name is"SUMAN"
# And my native is 'Hoskote'
# '''
print(single_and_double_codes_string)