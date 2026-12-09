# Here the user can enter the value like in any form or anything 

Name = input("Enter your name :")
print("Hello" ,  Name ) # Hello Joe

# 1. Using + operator
a = "Hello"
b = "Python"
print(a + " " + b) # Hello Python

# 2. Using += operator
name = "Hello"
name += " World"
print(name) # Hello World

# 3. Using str() for numbers (Converts values into strings)
age = 23
print("Age: " + str(age)) # Age: 23

# 4. Using f-string (f-strings are recommended for formatting)
name = "John"
age = 23
print(f"My name is {name}, age {age}")

# 5. Using join() (Joins multiple strings)
words = ["Python", "is", "easy"]
print(" ".join(words)) # Python is easy

# 6. Using comma in print()
first = "Hello"
second = "World"
print(first, second) # Hello World