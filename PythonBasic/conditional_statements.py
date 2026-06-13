from FunctionalProgramming.function_definition import process_monthly_data, process_monthly_data_dynamic

a=10
b=20
if a!=0 and a < b:
    print("a is lesser than b")
else:
    print("a is greater than b")

print("end of the program")

print("--------------------------------------")
process_monthly_data()
print("--------------------------------------\n")
process_monthly_data_dynamic(["january"], 30)

# print(type(input("enter a number : ")))
#
# print(type(input("Please provide your age:")))
#
# print(type(int(input("Please provide your age:"))))
#
# age=int(input("enter your age: ")) # str(), float(), bool(), int()
#
# if age > 18:
#     print("you are eligible to vote")
# elif age == 18:
#     print("you are just eligible to vote")
# else:
#     print("you are not eligible to vote")
#
# x= int(input("enter a number: "))
#
# x=int(input("enter a number: "))

# match x:
#     case 0:
#         print("x is zero")
#     case 1:
#         print("x is one")
#     case 2:
#         print("x is two")
#     case _:
#         print("x is greater than 2")
#
# env=input("enter the environment: ")
#
# match env:
#     case "dev":
#         print("you are in dev environment")
#     case "qa":
#         print("you are in qa environment")
#     case "prod":
#         print("you are in prod environment")
#     case _:
#         print("invalid environment")






