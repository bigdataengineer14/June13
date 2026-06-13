f1=open('C:/Users/bigda/PycharmProjects/PythonProject2/src/main/pythonBasics/variablesAndOperators.py', 'r')
content=f1.read()
print(content)
f1.close()

f2=open('../FunctionalProgramming/functional_programming.py', 'r')
content1=f2.read()
print(content1)
f2.close()

with open('../FunctionalProgramming/functional_programming.py', 'r') as file:
    content2 = file.read()
    print(content2)

try:
    with open('test1.txt', 'r') as f3:
     content3 = f3.read()
     print(content3)
except Exception as e:
    print(e)
    print("File not found. Please check the file path.")
finally:
    print("File operation completed.")

with open('test1.txt', 'r') as f4:
    lines = f4.readline()
print(lines)
# #
with open('test1.txt', 'r') as f5:
    lines = f5.readlines()
print(lines)

with open("test1.txt", "w") as f6:
    f6.write("This is a new line is added \n")

with open("test1.txt", "a") as f7:
    f7.write("This line is appended \n")

import os
os.rename("C:/Users/bigda/Desktop/Test3.txt", "C:/Users/bigda/Desktop/Test003.docx")
print(os.path.exists("C:/Users/bigda/Desktop/Test003.docx"))
os.remove("C:/Users/bigda/Desktop/Test003.docx")
os.mkdir("TestFolder")
print(os.listdir("."))
print(os.getenv("JAVA_HOME"))
os.environ["ENV"]="dev"
print(os.getenv("ENV"))

#
from pathlib import Path
file = Path("function_call.py") # os.path.exists("functions.py")
if file.exists():
   print("File exists")
else:
   print("File not found")
file.rename("function_call.py")
file.unlink()

import pickle as p
data = {"name": "Alice", "age": 25, "city": "New York"}
#
with open("data.pkl", "wb") as f8:
    p.dump( data, f8)

with open("data.pkl", "rb") as f7:
    loaded_data = p.load(f7)
    print(loaded_data)
# (b) Reading an object from a file

import json as j

# data = {"name": "Alice", "age": 25, "city": "New York", "salary":40000}
# with open("data.json", "w") as f10:
#    j.dump(data, f10)

with open("data.json", "r") as f9:
    loaded_data = j.load(f9)
print(loaded_data)

# (b) Reading a JSON file
#
import csv

data = [["Name", "Age", "City"], ["Alice", 25, "New York"], ["Bob", 30, "Los Angeles"]]
with open("data.csv", "w",  newline="") as file:  # \n
      w = csv.writer(file)
      w.writerows(data)
# (b) Reading from a CSV file

with open("data.csv", "r") as file:
    r = csv.reader(file)
    print(r)
    for row in r:
        print(row)


#
