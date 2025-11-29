import functions
operation = input("Choose an operation from: addition(1), subtraction(2), multiplication(3), division(4), potentation(5), rooting(6), integer division(7), remainder when dividing(8)): ")
while operation != "":
  first_number = float(input("Type in the first number: "))
  second_number = float(input("Type in the second number: "))
  try:
    if operation == "1":
      print(functions.addition(first_number, second_number))
    elif operation == "2":
      print(functions.subtraction(first_number, second_number))
    elif operation == "3":
      print(functions.multiplication(first_number, second_number))
    elif operation == "4":
      print(functions.division(first_number, second_number))
    elif operation == "5":
      print(functions.potentiation(first_number, second_number))
    elif operation == "6":
      print(functions.rooting(first_number, second_number))
    elif operation == "7":
      print(functions.int_div(first_number, second_number))
    elif operation == "8":
      print(functions.rem_int_div(first_number, second_number))
  except ValueError:
    print("You have given an incorrect input, try again!")
  operation = input("Choose an operation from: addition(1), subtraction(2), multiplication(3), division(4), potentation(5), rooting(6), integer division(7), remainder when dividing(8)): ")
print("Thank you for using my calculator, have a nice day!")