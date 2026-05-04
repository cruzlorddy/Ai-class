# # print("Hello, art!")
  
# age = 25
# print = "john"
# _na8me = "Alice tunde"
# # print(_na8me)
# # print(_na8me, "is", Age, "years old.")
# first_name = "Alice"
# last_name = "Smith"


# APP_NAME = "MyApp"
# VERSION = "1.0.0" 
# # Integers (int)
# temperature = -15
# temperature_of_water = 0 
# #  interger arithemtic
# # print(10 + 3)
# # print( 10 - 3)
# # print(10 * 3 )
# # print( 10 / 3 )
# # float
# pi = 3.141
# price = 19.99
# print(price * 5)
# #  string
# gretting = "hello"
# language = "python"
# message = gretting + "," + language + "!"
# print('boy' * 3)
# greeting2 = gretting.upper()
# print(gretting.upper())
# print(language.lower())
# animal = "cat"
# print(animal.replace("a", "o"))
# # string index and slicing
# #  tool = "pythons"
# print(tool[0])  
# print(tool[1:4]) # Output: "tho"
# print(tool[-1])  # Output: n
# print(tool[:3])  # Output: "pyt"
# print(tool[::2]) # Output: "ptn"
# # bool
# test = 10 > 5
# print(test)
# print(10 > 5)
# print(5 < 16)
# print(10 != 5)



# print(bool(42))

# #  type conversion 
# x = int("42")
# z = float("3.8")
# print(z)


# # Operators & Expressions
# #  1 arithmetic operators
# #  2 logical operators
# # 3 comparison operators

# 7 + 3 # add
# 7 -1 # subtract
# 7 * 3 #multiply
# 7 / 2 # divide 3.5
# 7 // 2 # floor division 3
# 7 % 3 # modulo
# 2 ** 8 # exponential 
# 2 * 8 
# # comaprison operator 


# print(a == b) # False — equal to
# print(a != b) # True — not equal to
# print(a < b) # True — less than
# print(a <= b) # True — less than or equal
# print(a > b) # False — greater than
# print(a >= b) # False — greater than or equal

# #  logical operators 
# # The Three Logical Operators = and, or , not

# age = 25
# has_license = True

# # Both conditions must be True
# if age >= 18 and has_license:
#     print("You are eligible to drive.")
# else:
#     print("You cannot drive.")

    
# is_weekend = False
# is_holiday = True

# # Only one needs to be True
# if is_weekend or is_holiday:
#     print("Time to relax!")

 
# is_raining = False

# # "not False" becomes True
# if not is_raining:
#     print("Let's go for a walk.")

#     # Conditional statements let your program make decisions.

#     score = 86 
#     if score >= 90:
#         grade = 'A'
#     elif score >= 80:
#         grade = 'B'
#     elif score >= 70:
#         grade = 'C'
#     elif score >= 60:
#         grade = 'D'
#     else:
#         grade = 'F'
#     print(f'Score: {score} → Grade: {grade}') # Score: 72 → Grade: C













# loops 

#  while loop
# A while loop in Python repeatedly executes
#  a block of code as long as a specified Boolean condition remains True

i = 1
while i < 6:
    print(i)
    i += 1 

password = ""
while password != "secret123":
    password = input("Enter the correct password: ")

print("Access granted!")




import time
import random

attempts = 0
max_retries = 3
connected = False

while attempts < max_retries and not connected:
    attempts += 1
    print(f"Connection attempt {attempts}...")
    
    # Simulate a 20% chance of success
    if random.random() < 0.2:
        connected = True
        print("Successfully connected!")
    else:
        print("Connection failed. Retrying in 1 second...")
        time.sleep(1)

if not connected:
    print("Could not connect after several attempts.")
