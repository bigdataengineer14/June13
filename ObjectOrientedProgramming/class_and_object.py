# class House:
#     _color="white"
#     # def __init__(self):   # __init__ is a constructor
#     #     print("This is a constructor of House class")
#     def _display(self):
#         print("This is a", self.color, "house")
#         # print(f"door : {door} and window : {window}")
#
#
#     def show(self):
#         print("This is a method of House class")
#
#     def __init__(self, color, location, door, window):  # __init__ is a constructor
#         self.color=color
#         self.location=location
#         self.door=door
#         self.window=window
#         print(f"constructor param : {color} and {location}")
#         print(f"object variables : {self.color} and  {self.location}")
#         print(f"door : {self.door} and window : {self.window}")
#         # self.display(self.door, self.window)
#
#
# # h1=House()
# # h2=House()
#
# h1=House("red", "Delhi", 4, 5)
# # h2=House("blue", "Mumbai")
# # print(h1.color)
# # h1.display()
# # h1.show()
#
# class Demo:
#     # def __init__(self, name, age):
#     #     self.name=name
#     #     self.age=age
#     def access_data_members(self):
#         h4=House("yellow", "Bangalore", 2, 3)
#         h4._display()
#         print(h4._color)
#
# d1=Demo()
# d1.access_data_members()
#
#
# class Employee:
#     def __init__(self, salary, bonus):
#         self.__salary = salary
#         self.__bonus=bonus
#         # Private variable
#     def get_salary(self):
#         return self.__salary  # Getter method
#
#     def get_bonus(self):
#         return self.__bonus  # Getter method
#
#     def set_salary(self, salary):
#         self.__salary = salary  # Setter with validation
#
#     def set_bonus(self, bonus):
#         self.__bonus = bonus  # Setter with validation
#
# emp = Employee(50000, 5000)
# print(emp.get_salary())  # Output: 50000
# emp.set_salary(60000)
# print(emp.get_salary())
# print(emp.get_bonus())
# emp.set_bonus(6000)
# print(emp.get_bonus())
#
# class Vehicle:    #parent class, base class, super class
#     def start(self):
#         print("Vehicle is starting...")
#     def stop(self):
#         print("Vehicle is breaking...")
#
# class Bike(Vehicle):    #child class, derived class, sub class
#     def ride(self):
#         print("Riding the bike...")
#
# b1=Bike()
# b1.start()
# b1.stop()
# b1.ride()
#
# v1=Vehicle()
# v1.stop()
# v1.start()
#
#
# class Father:
#     def height(self):
#         print("Height is 6 feet")
#
# class Mother:
#     def color(self):
#         print("Color is fair")
#
#     def height(self):
#         print("Height is 5.6 feet")
#
# class Child(Mother, Father):
#     def show(self):
#         print("Child's features:")
#
# c1=Child()
# c1.height()
# c1.color()
#
# class Mammal:
#     def eat(self):
#         print("Animal is eating")
#
# class Animal(Mammal):
#     def walk(self):
#         print("Mammal is walking")
#
# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")
#
# a1=Animal()
# d1=Dog()
#
#
# class Parent:
#     def show(self):
#         print("Parent class")
# class Child1(Parent):
#     def show_child1(self):
#         print("Child 1 class")
# class Child2(Parent):
#     def show_child2(self):
#         print("Child 2 class")
# class Child3(Parent):
#     def show_child3(self):
#         print("Child 3 class")
#
# c1 = Child1()
# c2 = Child2()
# c1.show()
# c1.show_child1()
# c2.show()
# c2.show_child2()
#
#
# class A:
#     def method_a(self):
#         print("Method A")
# class B(A):
#     def method_b(self):
#         print("Method B")
# class C(A):
#     def method_c(self):
#         print("Method C")
# class D(B, C):
#     def method_d(self):
#         print("Method D")
# d = D()
# d.method_a()
# d.method_b()
# d.method_c()
# d.method_d()

class LoggerMixin:
    def log(self, message):
        print(f"Log: {message}")


class Payment(LoggerMixin):
    def process_payment(self, amount):
        self.log(f"Processing payment of ${amount}")
        print("Payment processed successfully")

class order(LoggerMixin):
    def place_order(self, order_id):
        self.log(f"Placing order with ID: {order_id}")
        print("Order placed successfully")

class Notification(LoggerMixin):
    def send_notification(self, message):
        self.log(f"Sending notification: {message}")
        print("Notification sent successfully")


class Overload:
    def add(self, a:int, b:str):
        print("Method1")
        return a,b

    def add(self, a:str, b:int):
        print("Method2")
        return a,b

    def add(self, a, b, c):
        print("Method3")
        return a, b + c

o1=Overload()
# o1.add(10, "xyz")
o1.add("abc", 20)
o1.add(10, 20, 30)

class Override:
    def add(self, a, b):
        print("Parent method")
        return a + b

class Child(Override):
    def add(self, a, b):
        print("Child method")
        return a * b
#
o2=Override()
o2.add(100, 200)

c2=Child()
c2.add(300,400)

class Dog:
    def sound(self):
        print("Dog barks")
#
class Cat:
    def sound(self):
        print("Cat meows")

def make_sound(obj):
    obj.sound()

d3=Dog()
make_sound(d3)
make_sound(Cat())

from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
       pass

    @classmethod
    def display(cls):
        print("This is a shape class")

    @staticmethod
    def info():
        print("This is a static method of Shape class")

Shape.display()
Shape.info()


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def circumference(self):
        return 2 * 3.14 * self.radius

    def area(self):
        print(3.14 * self.radius ** 2)


c4=Circle(10)
c4.area()
c4.info()
c4.display()














