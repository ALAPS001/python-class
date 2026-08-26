# information about myself
# firstname = input("Enter your firstname: ")
# print(f"my firstname is {firstname}")

# lastname = input("Enter your lastname: ")
# print(f"my lastname is {lastname}")

# age = input("Enter your age: ")
# print(f"i am {age} yrs old")

# address = "no.24 circular road pipeline"
# print(f"my address is {address}")

# SOO = "delta state"
# print(f"i'm from {SOO}")

# height = "6.3FT"
# print = (f"i'm {height} tall")

# voters registration system
# age = int(input("Enter your age: "))
# is_logged_in = bool(input("do you have a voter's card? (True/False): "))
# if age >= 18:
#     print("you are eligible to vote")
#     print("you are an adult")
# else:
#     print("you are not eligible to vote")
#     print("you are a minor")

info = {
    "Name": "Greatman",
    "Age": 22,
    "Course": "Python",
    "State": "Delta state",
    "Height": "6.3ft",
    "Favourite food": "Beans",
    "Favourite hobby": "Basketball"
}
print(info["Name"])
print(info["Age"])
print(info)

months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
print(months[0])
print(months[11])

def is_even(number):
    return number % 2 == 0

    num = int(input("Enter a number: "))

    if is_even(num):
        print(f"{num} is even.")
    else:
        print(f"{num} is odd.")