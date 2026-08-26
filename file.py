# file = open("student.txt", "r")

# content = file.read()

# print(content)

# file.close()

# with open("student.txt", "r") as file:
#     content = file.read()
#     print(content)

# # READ LINE BY LINE
# with open("student.txt", "r") as file:
#     for line in file:
#         print(line)
# # REMOVE WHITESPACE
#         print(line.strip())

# WRITE INTO A FILE
# with open("student.txt", "w") as file:
#     file.write("john\n")
#     file.write("mark\n")
# print("file that has been written")

# # APPEND TO FILE
# with open("student.txt", "a") as file:
#     file.write("johnson\n")

name = input("enter your name:")
with open("student.txt", "a") as file:
    file.write(name + "\n")
    print("student added successfully")