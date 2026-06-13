
def add(a, b):
    c=100
    return a + b + c

print(add(10, 20))
print(add(10, 20))
print(add(10, 20))
print(add(10, 20))

bonus=100

def add_bonus(salary):
    return salary + bonus

print(add_bonus(1000))
print(add_bonus(1000))

bonus=100
def get_bonus():
    global bonus
    bonus=bonus+50
    return bonus

print(get_bonus())
print(get_bonus())
print(get_bonus())
print(get_bonus())

def calculate_bonus(salary):
    return salary * 0.1

# bonus_func=calculate_bonus  # stored into a variable
# print(bonus_func(1000))   # calculate_bonus(1000)

def process_salary(func, salary):
     print(func(salary))   # calculate_bonus(10000)

process_salary(calculate_bonus, 10000)

def add(a, b):
    return a + b

def get_function():
    return add

f=get_function()   #f()=add() or f=add
print(f(10, 20))


def outer(msg):
    def inner():
        print(msg)
    return inner

message=outer("hello world")  #message=inner, inner()= message()
message()

def factorial(n):
    if n==1:
       return 1
    return n * factorial(n-1)
print(factorial(5))


def factorial(n, result=1):
    if n==1:
       return result
    return  factorial(n-1, result* n)
print(factorial(5))

try:
    print(10 / 0)  # Division by zero
except ZeroDivisionError:
    print("Cannot divide by zero!")


def read_number():
    try:
        int(input("Enter a number: "))
    except ValueError:
        print("Invalid input! Please enter a valid integer.")
        return None
    else:
        print("Number read successfully.")
    finally:
        print("Execution of read_number() is complete.")

read_number()



