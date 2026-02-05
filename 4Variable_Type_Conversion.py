name = "Suman" #string
age = 20 #integer
is_married = False #boolean
weight = 60.5 #float

print(type(name)) #<class 'str'>

age_float = float(age) #convert integer to float

print(type(age_float)) #<class 'float'>
print(age_float) #20.0

#Example1
s = "10010" #string

print(s+age) #error - TypeError: can only concatenate str (not "int") to str

print (int(s)+age) #10030

#Example2
s = "Suman" #string

print(int(s)) #error - ValueError: invalid literal for int() with base 10: 'Suman'

