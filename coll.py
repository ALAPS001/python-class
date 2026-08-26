# students = ["Greatman", "rutherford",]
# print(students)
# # change content
# students[0]= "Daniel"
# print(students)
# # add new content
# students.append("Frank")
# print(students)
# # insert
# students.insert(1, "joy")
# print(students)
# # remove
# students.remove("rutherford")
# print(students)
# # you can add the index
# # pop
# students.pop()
# print(students)

# courses = ["Python", "Claude", "Java"]
# for course in courses:
#     print(course)

# courses.sort()
# courses.reverse()
# print(courses)

# occ = courses.count("Python")
# print(occ)

# fruits = ["mine", "you"]
# fruits.append("has")
# print(fruits)

# fruits = ["apple", "banana", "orange"]

# removed = fruits.pop(1)

# print(removed)
# print(fruits)

fruits = ["apple", "banana", "pineapple", "orange", "mango"]
print(fruits[0])
print(fruits[2])
print(fruits[4])

numbers = [10, 20, 30, 40, 50]
numbers[2] = "35"
numbers.append(60)
numbers.pop(1)
print(numbers)

names = ["Greatman", "wisdom", "joy", "ogechi", "fola"]
print(len(names))

info = ["Greatman", "22", "green", "beans"]
name, age, color, food = info
print(name)
print(age)
print(color)
print(food)

numbers = {1, 2, 2, 3, 4, 4, 5, 5, 5}
print(numbers)

colors = {"red", "blue", "green"}
colors.add("yellow")
colors.remove("blue")
print(colors)

student = {
    "name": "Greatman",
    "age": 22,
    "course": "Python",
    "score": 200,
}
student["age"] = "19"


student = {
    "name": "John",
    "age": 18,
    "course": "Python"
}
student["score"] = 85
print(student)

numbers = {1, 2, 3, 4, 5, 4, 3, 2, 1}
print(numbers)

days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday")
print(days[0])

names = ["John", "Peter", "John", "Mary", "Peter"]
unique_names = list(set(names))
print(unique_names)
unique_names = list(set(names))

# numbers = [12,45,7,89,34,23]


numbers = [2,5,2,8,2,9,2]
print(numbers.count(2))
for number in numbers:
    print(numbers)

names = ["john","mary","peter","david"]
names.reverse()
print(names)

numbers = (2,5,2,7,2,9,4)
print(numbers.count(2))

animals = ("dog","cat","lion","tiger","elephant")
print(animals[lion])

a={1,2,3,4,5}
b={4,5,6,7,8}
common= a & b
print(common)