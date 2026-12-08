''' # int - Whole numbers # float -	Decimal numbers
    # complex - Complex numbers # str -	Text / Characters
    # bool - True or False

    # list -	Ordered, mutable collection
    # tuple	- Ordered, immutable collection
    # range	 - Sequence of numbers
    # dict - Key-value pairs
    # set -	Unordered collection of unique values
    # frozenset	- Immutable set
    # bytes	- Immutable binary data 
    
- type() - Checks data type.
- int() - Converts to integer.
- float() - Converts to float.
- str() - Converts to string.
- bool() - Converts to Boolean.
- len() - Returns number of elements.'''

# 1. NUMERIC TYPES
age = 23                  # int
price = 99.5              # float
number = 2 + 3j           # complex

# 2. STRING
name = "john"          # str

# 3. BOOLEAN
is_student = True         # bool
is_active = False

# 4. RANGE
numbers = range(1, 6)

# 5. FROZENSET (Immutable Set like const)
fixed_numbers = frozenset({1, 2, 3})

# 6. NONE
result = None

print(type(age))
print(type(name))
print(type(fruits))
print(type(student))

#---------------------------------------------------------------------------------------------------------------------------------------------#

''' List	Tuple	       Set          Dictionary
    []	     ()	           {}	        {key:value}
  Mutable 	Immutable    Mutable	      Mutable
  Allows duplicates	  No duplicates	    Unique keys
 Ordered	Ordered	      Unordered	   Insertion ordered 
 Index	    Index	    No indexing	         Key  #access '''

# List
fruits = ["Apple", "Mango", "Banana"]

# Tuple
colors = ("Red", "Blue", "Green")

# Set
numbers = {1, 2, 3, 3}

# Dictionary
student = {
    "name": "John",
    "age": 23,
    "city": "Delhi"
}

print(fruits)
print(colors)
print(numbers)  # {1, 2, 3}
print(student["name"])  # John