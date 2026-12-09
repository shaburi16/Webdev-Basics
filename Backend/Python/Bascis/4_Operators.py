# 1. Arithmetic Operators (Does mathematical operations)

a = 10
b = 3
print(a + b)   # Addition → 13
print(a - b)   # Subtraction → 7
print(a * b)   # Multiplication → 30
print(a / b)   # Division → 3.333
print(a // b)  # Floor Division → 3
print(a % b)   # Modulus → 1
print(a ** b)  # Exponent → 1000

#------------------------------------------------------------------------------------------------------------------------#

# 2. Assignment Operators (Assign values to variables or update their existing values)

''' - = → Assigns a value.
    - += → Adds and updates.
    - -= → Subtracts and updates.
    - *= → Multiplies and updates.
    - /= → Divides and updates.
    - //= → Floor divides and updates.
    - %= → Finds remainder and updates.
    - **= → Calculates power and updates. '''

x = 10

x += 5
print(x)     # 15
x -= 3
print(x)     # 12
x *= 2
print(x)     # 24
x /= 4
print(x)     # 6.0
x //= 2
print(x)     # 3.0
x %= 2
print(x)     # 1.0
x **= 3
print(x)     # 1.0

#----------------------------------------------------------------------------------------------------------------------------------#

# 3. Comparison Operators (used to compare two values. They always return a Boolean resul)

''' Operator	Name	             Example	   Output
    ==	      Check 2 val	         a == b	       False
    !=	      Not equal to	         a != b	       True
    >	      Greater than	         a > b	       True
    <	      Less than	             a < b	       False
    >=	      Greater than or equal	 a >= b	       True
    <=	      Less than or equal	 a <= b	       False '''

age = 23

print(age == 23)  # True  
print(age != 18)  # True  
print(age > 18)   # True
print(age < 18)   # False 
print(age >= 18)  # True  
print(age <= 18)  # False 

#----------------------------------------------------------------------------------------------------------------------------------#

# 4. Logical Operators (used to combine multiple conditions. They return True or False.)

'''Operator	 Meaning	                          Example	        Output
    and	     Both conditions must be True	      True and False	False
    or	     At least one condition must be True  True or False	    True
    not	     Reverses the result	              not True	        False '''

age = 23
marks = 80

print(age >= 18 and marks >= 50)
# True 

print(age >= 18 or marks < 50)
# True (At least one condition satisfied)

print(not age >= 18)
# False 

#---------------------------------------------------------------------------------------------------------------------------------------#

# 5. Membership Operators (Check whether a value exists in a sequence )
''' Operator	Meaning
    in	        Value exists
    not in	    Value does not exist '''

fruits = ["apple", "mango"]

print("apple" in fruits)      # True
print("grapes" not in fruits) # True

#------------------------------------------------------------------------------------------------------------------------------------------#

# 6. Identity Operators (Check whether two variables refer to the same object in memory)
''' Operator	Meaning
    is	        Same object
    is not	    Different objects '''

x = [10, 20]
y = [10, 20]

print(x == y)  # True 
print(x is y)  # False

#---------------------------------------------------------------------------------------------------------------------------------------#

# 7. Bitwise Operators 

''' Operator	Name	    Meaning
    &	        AND	        Both bits must be 1
    \|	        OR	        At least one bit must be 1
    ^	        XOR	        Bits must be different
    ~	        NOT	        Inverts bits
    <<	        Left Shift	Shifts bits to the left
    >>	        Right Shift	Shifts bits to the right '''

a = 5  # Binary: 101
b = 3  # Binary: 011

print(a & b)   #  → 1
print(a | b)   #  → 7
print(a ^ b)   #  → 6
print(~a)      #  → -6
print(a << 1)  #  → 10
print(a >> 1)  #  → 2