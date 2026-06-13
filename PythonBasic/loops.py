

ls=[10, 20, 35, 45, 55, 50]
print(type(ls))

for i in ls:
    print(i)

for i in ls:
    if i % 2 ==0:   # 10%2, 20
        print(i)
    else:
        print("default block ",i)

for i in range(5):
    print(i, end=" ")

print("\n----------------------")

for i in range(1,6):
    print(i, end=" ")

print("\n----------------------")

for i in range(1,10,2):
    print(i, end=" ")


for i in range(1,6):
    if i == 3:
        continue
    print(i, end=" ")


print("\n----------------------")

for i in range(1,6):
    if i == 3:
        break
    print(i, end=" ")

count=0

while count < 5:
    print(count, end=" ")
    count += 1   #  count = count+1

print("\n----------------------")

count=5
while count > 0:
    print(count, end=" ")
    count -= 1

name="amit"
age=25
print("\n----------------------")
print("name, age")

print(f"{name}, {age}")

table ="employees"
query= f"select * from {table} where id=10"
print(query)
print("git version control")





