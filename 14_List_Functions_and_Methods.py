# *Common Functions*
numbers = [1, 56, 34, 2, 78, 21, 23, 56, 10, 14]
fruits = ["apple", "banana", "kiwi", "mango"]
mixed_list = [23, 14.5, "banana", True, None]

# 1. len() - Returns the number of items in an object (string, list, tuple, etc.)
print(len(numbers))  # Output: 10
print(len(fruits))   # Output: 4
print(len(mixed_list))  # Output: 5
print(len("Hello"))  # Output: 5

# 2. max() - Returns the largest item in an iterable (list, tuple, etc.) or the largest of two or more arguments.
print(max(numbers))  # Output: 10
print(max(fruits))   # Output: "mango" (based on alphabetical order)
print(max("Hello"))  # Output: "o" (based on alphabetical order)
#print(max(mixed_list))   '>' not supported between instances of 'str' and 'int'

# 3. min() - Returns the smallest item in an iterable (list, tuple, etc.) or the smallest of two or more arguments.
print(min(numbers))  # Output: 1
print(min(fruits))   # Output: "apple" (based on alphabetical order)
print(min("Hello"))  # Output: "H" (based on alphabetical order)
#print(min(mixed_list))   '<' not supported between instances of 'str' and 'int'

# 4. sum() - Returns the sum of all items in an iterable (list, tuple, etc.).
print(sum(numbers))  # Output: 295

# 5. sorted(list): Returns a new sorted list without changing the original list.
print(sorted(numbers))  # Output: [1, 2, 10, 14, 21, 23, 34, 56, 56, 78]
print(numbers)  # Output: [1, 56, 34, 2, 78, 21, 23, 56, 10, 14] (original list remains unchanged)


# common methods

# 1. index() - Returns the index of the first occurrence of a specified value in a list.
print(numbers.index(56))  # Output: 1 (index of the first occurrence of 56 in the list)
print(fruits.index("kiwi"))  # Output: 2 (index of "kiwi" in the list)
print(mixed_list.index(True))  # Output: 3 (index of True in the list)

# 2. count() - Returns the number of occurrences of a specified value in a list.
print(numbers.count(56))  # Output: 2 (number of occurrences of 56 in the list)
print(fruits.count("banana"))  # Output: 1 (number of occurrences of "banana" in the list)

# 3. reverse() - Reverses the order of the elements in a list.
numbers.reverse()
print(numbers)  # Output: [14, 10, 56, 23, 21, 78, 2, 34, 56, 1]

# 4. sort() - Sorts the elements of a list in ascending order.
numbers.sort()
print(numbers)  # Output: [1, 2, 10, 14, 21, 23, 34, 56, 56, 78]

# nested list

nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(nested_list[0])  # Output: [1, 2, 3] (first sublist)
print(nested_list[1])  # Output: [4, 5, 6] (second sublist)
print(nested_list[2])  # Output: [7, 8, 9] (third sublist)
print(nested_list[0][1])  # Output: 2 (second element of the first sublist)
print(nested_list[1][2])  # Output: 6 (third element of the second sublist)



