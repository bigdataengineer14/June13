# print("process_january_data")
# print("send_january_report")
#
# print("process_february_data")
# print("send_february_report")
#
# print("process_march_data")
# print("send_march_report")
#
# print("process_april_data")
# print("send_april_report")
#
# print("process_may_data")
# print("send_may_report")
from typing import List

#
def process_monthly_data():
    months = ["january", "february"]
    for month in months:
        print(f"process_{month}_data")
        print(f"send_{month}_report")
        process_monthly_data_dynamic(["july"],10)


def process_monthly_data_dynamic(months:list, days:int):
    for month in months:
        print(f"process_{month}_data for {days}" )
        print(f"send_{month}_report")
#
def positional_arguments(a:int,b:int, c:int):
    print(a,b,c)
#
def keyword_arguments(a:int,b:int):
    print(a,b)
#
#
def default_arguments(a:int,b=20):
    print("default call", a,b)
#
#
def variable_length_arguments(*a):
    print("default call", a)
#
#
def keyword_variable_length_arguments(**data):
    print("default call", data)
#
#
def addition_of_two_numbers(num1:int, num2:int) -> int:
    add = num1 + num2
    print("addition of two numbers is: ", add)
    return add
#
# print(addition_of_two_numbers(10, 20))
#
# result=addition_of_two_numbers(20, 35)
# print(result)
#
# c=10
#
# print("value of c before modification : ", c)
#
# def total_scope(a, b):
#     global c
#     c=200
#     d=100
#     total=a+b+c+d
#     print("total is: ", total)
#     print("value of d", d)
#
# total_scope(25, 50)
# print("value of c after modification : ", c)
#
#
# numbers = [10, 20, 30, 40, 50]
# print(numbers)
# # Using list() Constructor
# my_list = list({10, 20, 30, 40, 50})
# print(type(my_list))
# # Creating an Empty List
# empty_list = []
# empty_list2 = list()
#
# mixed_list = [10, "Mango", 3.5, True]
# # Lists inside lists:
#
# numbers = [10, 20, 30, 40, 50] #last index= len(numbers)-1
# print(len(numbers))
# print(numbers[2])
#
# print(numbers[-1])
# print(numbers[-2])
# print(numbers[-3])
# print(numbers[-4])
# print(numbers[-5])
#
# nested_list = [[1,2,3], [4,5,6], [7,8,9]]
# print(nested_list[2][2])
#
#
# numbers=[10,20,30,40,50, 60, 70]
# print(numbers[1:4]) # Output: [20, 30, 40] (From index 1 to 3)
# print(numbers[:3]) # Output: [10, 20, 30] (From start to index 2)
# print(numbers[2:]) # Output: [30, 40, 50] (From index 2 to end)
# print(numbers[::2]) # Output: [10, 30, 50] (Every 2nd element)
# print(numbers[::-1]) #
#
#
# names = ["Ravi", "Sita", "Rahul"]
# for name in names:
#      print(name)
#
# for j in range(len(names)):
#      print(f"Index {j}: {names[j]}")  # numbers[0], numbers[1], numbers[2]
#      if names[j]== "Ravi":
#             print("Ravi is present in the list")
#
# # Using while Loop
# i = 0
# while i < len(numbers):   # last index length-1, 7
#     print(numbers[i])
#     i += 1
#
# i=6
# while i >= 0:
#     print(numbers[i], end=" ")  # [::-1]
#     i -= 1
#
# print()
# # Updating an element
#
# numbers = [10, 20, 30, 40, 50]
# numbers[1] = 25   # numbers[1] = numbers[1] + 25
#
# print(numbers) # Output: [10, 25, 30, 40, 50]
# # Updating multiple elements
# numbers[1:4] = [22, 33, 55]
# print(numbers) # Output: [10, 22, 33, 40, 50]
# # Adding elements
# numbers.append(60)
# print(numbers)
#
# # numbers.append([70,90])
# # print(numbers)
#
# numbers.extend([100,199])
# print(numbers)
#
# numbers.insert(1, 15)
# print(numbers)
#
# list1 = [1, 2, 3]
# list2 = [4, 5, 6]
#
# list3=list1 + list2
# print(list3)
#
# # Repetition (* Operator)
# # print(list1 * 3) #
#
# list4=list1 * 3
# print(list4)
#
# numbers=[10, 22, 33, 40, 50,99, 60, 70, 80]
# print("original list: ", numbers)
#
# numbers.remove(99)
#
# print(numbers) # Output: [10, 22, 33, 40, 50, 60, 70, 80]
# numbers.pop(2)
# print(numbers)  # Output: [10, 22, 40, 50, 60, 70, 80]
#
# numbers.pop()
# print(numbers)
#
# numbers.pop()
# print("new list : " ,numbers)
#
# # print(numbers.pop(2))
#
# del numbers[2] # Deletes element at index 2
# print(numbers)  # Output: [10, 22, 50, 60, 70, 80]
# # del numbers     # Deletes entire list along with structure
#
# numbers.clear()
# print(numbers)
#
# numbers=[10, 22, 33, 40, 50, 99, 40, 60, 40]
# print(len(numbers)) # Output: 7 -> Number of elements in the list
# # Counting Occurrences
# print(numbers.count(40)) # Output: 1 ->Count of 40 in the list
# # Finding Index
# print(numbers.index(50)) # Output: 4 -> Index of first occurrence of 50
# # Sorting a List
# numbers.sort()
# print(numbers) # Output: [10, 22, 33, 40, 50, 60, 99]
# # Reversing a List
# numbers.reverse()
# print(numbers) # Output: [60, 99, 50, 40, 33, 22, 10]
# # List Comprehensions
# # squared = [x*x for x in range(1,5)]   # 0, 1,2,3,4
# # print(squared)
#
#
# numbers = [1, 2, 3, 4]
# squared = list(map(lambda x: x * x, numbers))
# print(squared)  # Output: [1, 4, 9, 16]
#
# numbers = [10, 25, 30, 45]
# even = list(filter(lambda x: x % 2 == 0, numbers))
# print(even)  # Output: [10, 30]
#
# from functools import reduce
# numbers = [1, 2, 3, 4]
# total = reduce(lambda x, y: x * y, numbers)
# print(total)  #
#
# numbers=[10, 20, 30, 40, 50]  #  [50, 40, 30, 20, 10]
#
# numbers.sort()
# numbers.reverse()
# print(numbers) # Output: [50, 40, 30, 20, 10]
#
# for i in range(len(numbers)):
#     print(numbers[1])
#     break
#
# numbers=[10, 20, 30, 40, 50]
# largest= numbers[0]  # 10
# second_largest= numbers[0] #10
#
# for num in numbers:
#     if num > largest:
#         second_largest=largest
#         largest=num
#
# print(largest)
# print(second_largest)
#
#
# # Two sum problem
# numbers=[10, 20, 30, 40, 50, 60, 70, 80, 90]
# target=100
#
# for i in range(len(numbers)):
#     for j in range(i+1, len(numbers)):
#       if numbers[i] + numbers[j] == target:  # numbers[0]+numbers[1]==100
#             print(f"Pair found: {numbers[i]} + {numbers[j]} = {target}")
#             break
#
# elements=[10, 20, 10, 30, 40, 40, 50]
# duplicate_values=[]
# unique_values=[]
#
# for i in range(len(elements)):
#     is_duplicate=False
#     for j in range(i+1, len(elements)):
#         if elements[i] == elements[j]:
#             duplicate_values.append(elements[i])
#             is_duplicate = True
#             break
#
#     if not is_duplicate and elements[i] not in duplicate_values:
#         unique_values.append(elements[i])
#
# print(duplicate_values)
# print(unique_values)
#
# # frequency / count of elements in a list
# elements=[10, 20, 10, 30, 10, 40, 20, 40, 50]
# elements.sort() # [10, 10, 10, 20, 20, 30, 40, 40, 50]
#
# count=1
# for i in range(len(elements) -1):
#     if elements[i] == elements[i+1]:
#         count+=1
#     else:
#         print(f"{elements[i]} found {count} times")
#         count=1


# for i in range(4):   # 0, 1,2, 3
#     for j in range(3):   # 0, 1, 2
#         print(i, j)


empty_tuple = ()
numbers = (10, 20, 30, 40, True, "Mango", 3.5)
print(numbers)
print(type(numbers))
fruits = ("Mango", "Apple", "Banana")

numbers1 = 10, 20, 30, 40
print(type(numbers1))

single_element_tuple=(10,)
print(type(single_element_tuple))

# constructor_tuple=tuple([10,20,30,40])
# print(type(constructor_tuple))
#
# constructor_tuple=tuple(list((10,20,30,40)))
# print(type(constructor_tuple))
#
# constructor_tuple=tuple({10,20,30,40})
# print(type(constructor_tuple))

my_tuple = ("Red", "Green", "Blue", "Yellow", "White", "Black", "Pink")
print(my_tuple[1])  # Output: Green
print(my_tuple[-1])
print(my_tuple[1:3])#
print(my_tuple[1:6:2])#

my_tuple = ("Red", "Green", "Blue", "Yellow")
for color in my_tuple:
    print(color)

person = ("Amit", 25, "Delhi")
name, age, city= "amit", 25, "delhi"
print(name, age, city)

# Unpacking a tuple
name, age, city = person
print(name, age, city)

my_tuple = ("Red", "Green", "Blue", "Yellow")

# AttributeError: 'tuple' object has no attribute 'append'

for tp in my_tuple:
    if "Red" in tp:
        print("Required color found")

for i in range(len(my_tuple)):
      if my_tuple[i]=="Yellow":
          print(f"required color {my_tuple[i]} is found")

t1 = (1, 2, 3, 2, 2, 4)
print(t1.count(2)) # Output: 3
#index()
print(t1.index(3)) # Output: 2
# len()
print(len(t1)) # Output: 6
# min() and max()
numbers = (5, 10, 2, 8, 3)
print(min(numbers)) # Output: 2
print(max(numbers)) # Output: 10
#sum()
print(sum(numbers)) # Output: 28

# sorted() : sorted() returns a list (not a tuple).
print(sorted(numbers)) # Output: [2, 3, 5, 8, 10]
sorted_tuple=sorted(numbers)
print(type(sorted_tuple))
# tuple() - Converting Other Data Types to Tuple
list_to_tuple = tuple([10, 20, 30])
print(list_to_tuple) #

marks=(10, 20, 40, 60, 70)
max_value=marks[0]  #10

for m1 in marks:
    if m1 > max_value:
      max_value=m1
print(max_value)

marks=(10, 20, 40, 60, 70,5)
min_value=marks[0]  #10

for m1 in marks:
    if m1 < min_value:
      min_value=m1
print(min_value)

summation=0

for m1 in marks:
    summation=summation+m1  #10, 30, 70, 130, 200, 205
print(summation)

t1 = (1, 2, 3)
t2 = (4, 5, 6)
result = t1 + t2
print(result) # Output: (1, 2, 3, 4, 5, 6)
#operator overloading
# Tuple Repetition (*)
t1 = (7, 8)
print(t1 * 3) # Output: (7, 8, 7, 8, 7, 8)
# Checking Membership (in and not in)
t2 = ("Python", "Scala", "Spark")
print("Scala" in t2) # Output: True
print("Java" not in t2) #

g=tuple((i*i for i in range(1,5)))
print(g)

num=[10, 20, 40, 60, 80]
even= (n if n %2==0 else 0 for n in num)
print(tuple(even))

# print(t5)
#
#
# name="python"

# print(name[0])
# print(name[-1])
# print(name[1:4])

#
# for ch in name:
#     print(ch, end=" ")
#
# print()
#
# for i in range(len(name)):
#     print(f"index {i} :  {name[i]}")
#
numbers = {1, 2, 3, 3, 4, 5, 5}
print(numbers)  #

ls=[10, 10, 20, 30, 30, 40]
s1=set(ls) # set(iterable)
print(s1)

fruits = {"apple", "banana", "cherry"}

fruits.add("mango")  # Adds mango to the set
print(fruits)
# remove(element): Removes an element, but throws an error if not found
# fruits.remove("banana")  # Removes banana from the set
# print(fruits)

fruits.discard("apple") # No error even if "Grapes" is not present
print(fruits)


fruits = {"Mango", "Apple", "Banana"}
removed = fruits.pop()
print(removed) # Output: (random element)
print(fruits) # Set after removal
# clear(): Removes all elements from the set.
fruits = {"Mango", "Apple", "Banana"}
fruits.clear()
print(fruits) #

set1 = {1, 2, 3}
set2 = {3, 4, 5}
print(set1 | set2)  # Union: {1, 2, 3, 4, 5}
print(set1.union(set2))  # Union: {1, 2, 3, 4, 5}
print(set1 & set2)  # Intersection: {3}
print(set1.intersection(set2))  # Intersection: {3}
print(set1 - set2)  # Difference: {1, 2}
print(set1.difference(set2))  # Difference: {1, 2}
# # issubset(set2)
set1 = {"Kafka", "Spark"}
set2 = {"Hadoop", "Kafka", "Storm", "Flink"}
print(set1.issubset(set2))  # Output: True
#
# # issuperset(set2)
set1 = {"Hadoop", "Kafka", "Spark", "Flink"}
set2 = {"Kafka", "Spark"}
print(set1.issuperset(set2))  #

set1 = {"Delhi", "Mumbai", "Chennai"}
set2 = {"Mumbai", "Kolkata", "Chennai"}
symDiff1 = set1 ^ set2   # Using ^ operator
symDiff2 = set1.symmetric_difference(set2) # Using method
print( symDiff1) # Output: {'Delhi', 'Kolkata'}
print( symDiff2) #

cities = {"Delhi", "Mumbai", "Chennai"}
print("Chennai" in cities and "Delhi" in cities)  # Output: True
print("Kolkata" not in cities)  # Output: True

fruits = {"Apple", "Mango", "Banana"}
if "Mango" in fruits:
    print("Mango is available!")
if "Grapes" not in fruits:
    print("Grapes are not available!")

allowed_users = {"admin", "manager", "supervisor"}
user = "employee"
if user not in allowed_users:
    print("Access Denied!")
else:
    print("Access Granted!")

fruits = {"Mango", "Apple", "Banana", "Grapes"}

for fruit in fruits:
    print(fruit)

summation=0
marks={10, 20, 40, 60, 70, 5}

for m1 in marks:
    summation=summation+m1  #10, 30, 70, 130, 200, 205
print(summation)

marks={10, 20, 40, 60, 70, 5}
marks=list(marks)
max_value=marks[0]  #10

for m1 in marks:
    if m1 > max_value:
      max_value=m1
print(max_value)

marks=(10, 20, 40, 60, 70,5)
min_value=marks[0]  #10

for m1 in marks:
    if m1 < min_value:
      min_value=m1
print(min_value)

# marks={10, 15, 20, 25, 65, 70}

numbers = {i*i  for i in range(1, 10) if i % 2 == 0}
print(numbers)  # Output: {1, 2, 3, 4, 5}
print(type(tuple(numbers)))
print(type(list(numbers)))

student = {"name": "Amit", "age": 20, "city": "Mumbai"} # key:value, key1:value1

# Duplicate keys are not allowed
students = {"Amit": 85, "Rahul": 90, "Amit": 95}
print(students)  # Output: {'Amit': 95, 'Rahul': 90}

# Duplicate values are allowed
students = {"Amit": 90, "Rahul": 90, "Neha": 85, "Naina":90}
print(students)  #

print(student["name"]) # Output: Amit
print(student["age"]) #
print(student["city"])
# print(students["Rahul"])
# print(students["Yash"])

# print(students.get("Naina"))
# print(students.get("Yash"))
print(students.get("Amit", "Not Found"))
print(students.get("Yash", "Not Found"))

student = {"name": "Amit", "age": 20, "city": "Mumbai"}

student["grade"] = "A"
# Updating a value
student["age"] = 21

print(student)

# # Checking if a Key or value Exists
students = {"Amit": 85, "Rahul": 90, "Neha": 95}

print("Rahul" in students)  # Output: True
print("Priya" not in students)  # Output: True
print(90 in students.values())  # Output: True
print(90 not in students.values())  #

keyList = set(students.keys())
valueList = set(students.values())
tupleList = set(students.items())   # key-value pair == tuple format

print(keyList) # Output: ['Amit', 'Rahul', 'Neha']
print(valueList) # Output: [85, 90, 95]
print( tupleList) # Output: [('Amit', 85), ('Rahul', 90), ('Neha', 95)]

info=[("name", "amit"), ("age", 25)]
d1=dict(info)
print(d1)

info=(("name", "amit"), ("age", 25))
d1=dict(info)
print(d1)

info={("name", "amit"), ("age", 25)}
d1=dict(info)
print(d1)

student1 = {"Amit": 85, "Rahul": 90}
student2 = {"Neha": 95, "Rahul": 88}
print(student1)
student1.update(student2)
print(student1)

# merged_student = student1 | student2
# print(merged_student)

merged_student = {**student1, **student2}
print(merged_student)

merged = student1.copy()   # student1 = {"Amit": 85, "Rahul": 90}

for k, v in student2.items():   # student12= {"Neha": 95, "Rahul": 88}
    merged[k] = v                # student["Urvi"]=85  Urvi :85,
print(merged)

print("------------------------------------------")

del merged["Neha"]
print(merged)
# del merged
# print(merged)

students = {"Amit": 85, "Rahul": 90, "Neha": 95}
# Remove "Rahul" and return his marks
marks = students.pop("Rahul")
print(marks) # Output: 90
print(students)

students = {"Amit": 85, "Rahul": 90, "Neha": 95}
removed_item = students.popitem()
print(removed_item) # Output: ('Neha', 95)
print(students) #
students.clear()
print(students)

print("========================================")


student= {'Amit': 85, 'Rahul': 88, 'Neha': 95}

for k in student:
    print(k, end=" ")

print()
for k in student.keys():
    print(k, end=" ")

print()
# Loop through values
for v in student.values():
    print(v, end=" ")

print()
# # Loop through key-value pairs
for s1 in student.items():
    print(s1)
#
for k, v in student.items():
    print(f"{k}: {v}")

new_student={'Amit': 85, 'Rahul': 88, 'Neha': 95}
ls=tuple(new_student.items())
print(ls)

for i in range(len(ls)):
    name, mark= ls[i]
    print(f"{name} -> {mark}")


numbers = [1, 2, 3, 4, 5]
squares = {num:num**2 for num in numbers}
print(squares) #

squares={i:i*i for i in range(1,6)}    # key:value  1:1, 2:4, 3:9
print(squares)

students = {"Amit": 85, "Rahul": 90, "Neha": 95}
updated_students = {name.upper(): marks+5 for name, marks in students.items()}
print(updated_students)

students = {"Amit": 85, "Rahul": 90, "Neha": 95}
swapped_dict = {marks: name for name, marks in students.items()}
print(swapped_dict)

