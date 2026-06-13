from FunctionalProgramming.function_definition import process_monthly_data, process_monthly_data_dynamic, positional_arguments, keyword_arguments, \
    default_arguments, variable_length_arguments, keyword_variable_length_arguments

print(".......................parameterized function ....................................\n")
process_monthly_data()
process_monthly_data_dynamic(["june"], 30)

print("\n------------------- arguments types [POSITIONAL] --------------------------------\n")

positional_arguments(10,20, 30)

print("\n------------------- arguments types [KEYWORD] ------------------------------------\n")
keyword_arguments(a=100, b=200)
keyword_arguments(b=150, a=50)

print("\n------------------- arguments types [DEFAULT] ------------------------------------\n")
default_arguments(250)
default_arguments(300, 30)

print("\n-------------------- arguments types [VARIABLE LENGTH] ----------------------------\n")
variable_length_arguments()
variable_length_arguments(250)
variable_length_arguments(300, 30)
variable_length_arguments(1,2,3,5,6,8,9,0,12,13,14,15,16,17,18,19,20)

print("\n-------------------- arguments types [VARIABLE LENGTH KEYWORD] ---------------------\n")
keyword_variable_length_arguments()
keyword_variable_length_arguments(name="amit)")
keyword_variable_length_arguments(name="amit", city="pune")
keyword_variable_length_arguments(name="amit", city="pune", marks=95, age=35)
