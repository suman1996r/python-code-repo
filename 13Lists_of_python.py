cars = ("suzuki", "toyota", "honda", "ford", "mercedes")
fruits = ["apple", "banana", "orange", "kiwi", "mango"]
numbers = [1, 23, 143, 14, 5]
mixed_list = ["apple", 23, 14.5, True, "banana"]

#Accessing elements in a list
print(cars[0])  # Output: "suzuki"
print(fruits[2])  # Output: "orange"
print(numbers[3])  # Output: 14
print(mixed_list[-1]) # Output: "banana"

print(mixed_list[1:3]) # Output: [23, 14.5]
print(cars[1:2]) # Output: ["toyota"]

#Modifying elements in a list

#Changing specific elements in a list
mutable_cars = list(cars)
mutable_cars[0] = "audi"
print(mutable_cars)  # Output: ["audi", "toyota", "honda", "ford", "mercedes"]- Here "Suzuki" is replaced with "audi"


#Adding elements to a list

#Appending an element to the end of a list
mutable_cars.append("bmw")
print(mutable_cars)  # Output: ["audi", "toyota", "honda", "ford", "mercedes", "bmw"]

#inserting an element at a specific index
mutable_cars.insert(2, "nissan")
print(mutable_cars)  # Output: ["audi", "toyota", "nissan", "honda", "ford", "mercedes", "bmw"]

#Removing elements from a list

mutable_cars.remove("honda")
print(mutable_cars)  # Output: ["suzuki", "toyota", "ford", "mercedes"]

#Removes the element at a specific index (or the last item if no index is provided).

print(fruits)

fruits.pop(2)
print(fruits)  # Output: ["apple", "banana", "kiwi", "mango"]

fruits.pop()
print(fruits)  # Output: ["apple", "banana", "kiwi"]

#Removing all elements from a list

fruits.clear()
print(fruits)  # Output: []


#Slicing of list

#list_name[start:stop:step]
# start = The index to start the slice (inclusive).
# stop = The index to stop the slice (exclusive).
# step = The number of steps to skip elements (default is 1).

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(numbers[0:5])  # Output: [1, 2, 3, 4, 5]
print(numbers[5:])   # Output: [6, 7, 8, 9, 10]
print(numbers[:5])   # Output: [1, 2, 3, 4, 5]
print(numbers[::2])  # Output: [1, 3, 5, 7, 9]
print(numbers[1::2])  # Output: [2, 4, 6, 8, 10]
print(numbers[::-1])  # Output: [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
print(numbers[::3])  # Output: [1, 4, 7, 10]
print(numbers[5::])  # Output: [6, 7, 8, 9, 10]
print(numbers[::5])  # Output: [1, 6]

