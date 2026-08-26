# conditon and if statement
# a = 10
# b = 100
# if b > a:
#     print("b is greater than a")
# else:
#     print("a is less than b")

# number = 15

# if number > 433:
#   print("The number is positive")
# else:
#   print("The number is negative")

# voters registration system
# age = int(input("Enter your age: "))
# if age >= 18:
#     print("you are eligible to vote")
#     print("you are an adult")
# else:
#     print("you are not eligible to vote")
#     print("you are a minor")

# is_logged_in = True
# is_logged_in = False
# if is_logged_in:
#     print("Welcome back!")
# else:
#     print("Please log in to continue.") 

# a = 33
# b = 33
# if b > a:
#   print("b is greater than a")
# elif a == b:
#   print("a and b are equal")
# else:
#     print("a is greater than b")

# username = "Emil"

# if len(username) > 0:
#   print(f"Welcome, {username}!")
# else:
#   print("Error: Username cannot be empty")

# age = int(input("Enter your age: "))
# if age >= 18:
#     print("you are an adult")
# elif age >= 13 and age < 18:
#     print("you are a teenager")
# else:
#     print("you are a child")

# score = int(input("enter your score: "))
# if score >= 70:
#     print("you got an A")
# elif score >= 60 and score < 70:
#     print("you got a B")
# elif score >= 50 and score < 60:
#     print("you got a C")
# elif score >= 40 and score < 50:
#     print("you got a D")
# else:
#     print("you failed the exam")

# number = int(input("Enter a number: "))
# if number > 0:
#     print("The number is positive.")
# elif number < 0:
#     print("The number is negative.")
# else:
#     print("The number is zero.")

username = str(input("Enter your username: "))
password = str(input("Enter your password: "))
if len(username) > 4:
    print("Username cannot be more than 4 characters.")

elif len(password) > 4:
    print("Password cannot be more than 4 characters.")
if username == "admin" and password == "1234":
    print("Login successful!")
elif username == "admin" and password != "1234":
    print("Incorrect password.")
else:
    print("User not found.")

# first_number = int(input("Enter the first number: "))
# second_number = int(input("Enter the second number: "))
# operator = str(input("Enter the operator: "))

# if operator == "+":
#     result = first_number + second_number
#     print(f"The result of {first_number} + {second_number} is: {result}")

# elif operator == "-":
#     result = first_number - second_number
#     print(f"The result of {first_number} - {second_number} is: {result}")

# elif operator == "*":
#     result = first_number * second_number
#     print(f"The result of {first_number} * {second_number} is: {result}")

# elif operator == "/":
#     result = first_number / second_number
#     print(f"The result of {first_number} / {second_number} is: {result}")

# else:
#     print("Invalid operator")