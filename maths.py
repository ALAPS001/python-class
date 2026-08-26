# print(4+4)
# number = input("solve 4+4: ")
# print(f"the answer is {number}")

# print("i will come", end=" "); print("but tomorrow")

# age = 12
# print("my age is", age, "years old")

# print(3-4*2)

# find even and odd numbers in a list
# number = 1,2,3,4,5,6,7,8,9,10
# # even numbers
# print(number[1::2])
# # odd numbers
# print(number[::2])

# find positive and negative numbers and zero in a list
number = 1,-1,2,-2,3,-3,4,-4,5,-5
# # positive numbers
# print(number[::2])
# # negative numbers
# print(number[1::2])
# # zero numbers
# print(number[0])

# a = 10
# b = 3
# print(a**b)
# print(10==10)
# print(10 != 5)
# print(10 > 5)
# print(5 > 3)
# print(10 >= 10)

# age = 20
# student = True
# print (age >= 18 and student)
# print (age >= 18 or student)
# print(not student)

# fruits = ["apple", "orange"]
# print("apple" in fruits)
# print("orange" in fruits)
# print("banana" in fruits)

# conditional statement
# age = int(input("enter your age: "))
# # print(age >= 18)
# print("you are an adult" if age >= 18 else "you are a minor")

score = int(input("enter your score: "))
maxScore = 100

if score > maxScore:
    print("invalid score")
if score >= 70 and score <= maxScore:
    print("you got an A")
elif score >= 60 and score < 70:
    print("you got a B")
elif score >= 50 and score < 60:
    print("you got a C")
elif score >= 40 and score < 50:
    print("you got a D")
else:
    print("You Failed")