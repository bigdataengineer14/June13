from FunctionalProgramming.function_definition import process_monthly_data, process_monthly_data_dynamic

print("hello world")

number: int=10
name="python"
is_active=True
price=10.999
phone_number=1234567890

print(type(number))
print(type(name))
print(type(is_active))
print(type(price))
print(type(phone_number))

a=10
b=20

print(a>b)
print(a<b)
print(a!=b)
print(a==b)
print(a>=b)
print(a<=b)

a=10
b=20

print(a!=0 and a<b )  # true , true =>  true
print( a>b or a!=b)
print(not a>b)

print(a+b)
print(b-a)
print(a*b)
print(b/a)
print(b%a)
print(a//b)  # 0.5 => 0
print(7//2)  # 3.5 => 3

x=3
y=2
print(x**y)

num1=6
num2=10
print(num1, num2)

num1= num1 ^ num2
num2= num1 ^ num2
num1= num1 ^ num2
#
print(num1, num2)

a=10
b=20

c=a
a=b
b=c

print("values after swapping: ", a, b)

a1=10
b1=25

a1,b1=b1,a1

print("values after swapping: ", a1, b1)

n1=15
n2=17

n1=n1+n2
n2=n1-n2
n1=n1-n2

print("values after swapping: ", n1, n2)

print("--------------------------------------")

process_monthly_data()
process_monthly_data_dynamic(["December"], 31)