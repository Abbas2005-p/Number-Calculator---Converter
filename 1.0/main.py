calculator = int(input("Enter 1 , 2 or 3 , Exit= 0:"))

while True:
    if calculator == 0:
        print("You Exit")
        break
    elif calculator == 1:
        from Package import binary_and_decimal
        binary_and_decimal()
    elif calculator == 2:
        from Package import bmi
        bmi()
    elif calculator == 3:
        from Package import unit_converter
        unit_converter()
    else:
        print("you most enter 0 , 1 , 2 , 3")
        break
