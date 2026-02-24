from package import bmi
from package import binary_or_decimal
from package import unit_converter

def show_help():
    print("Enter 1 to calculate your BMI by providing your weight and heightn.\n"
"Enter 2 to access the Binary and Decimal conversion section. \n"
"Enter 3 to use the Unit Converter for various measurements. \n"
"Enter 0 to Exit the program.")

while True:
    show_help()
    select_user = input("Enter the number for your operation according to the instruction:")
    try:
        select_user = int(select_user)
    except ValueError:
        print("Invalid input. please enter a number.")
        continue
    if select_user <= 0 and select_user >= 3 :
        print("Invalid option. Please choose 0, 1, 2, or 3.")
    else:
        if select_user == 0:
            print("You Exit")
            break
        elif select_user == 1:
            print("Enter 1 to calculate your BMI by providing your weight and heightn. \n" \
            "Enter 0 to Exit the program.")
            while True:
                select_conversion = input("Please enter 1 or 0 as instructed:")
                try:
                    select_conversion = int(select_conversion)
                except ValueError:
                    print("Invalid input. please enter a number.")
                    continue
                if select_conversion == 0:
                    print("You have exited the binary to decimal conversion area.")
                    break    
                elif select_conversion == 1:                
                    height = float(input("Enter your height:"))
                    weight = float(input("Enter your weight:"))
                    total = bmi.bmi(height , weight)
                    print(total)
                else:
                    print("Please select 0 or 1")
        elif select_user == 2:
            print("If you enter the number 1, the binary to decimal conversion will be activated.\n" \
            "Entering 2 will activate the decimal to binary conversion.\n" \
            "Enter 0 to exit the program ")
            while True:
                select_conversion = input("please enter the desired number according to the guide:")
                try:
                    select_conversion = int(select_conversion)
                except ValueError:
                    print("Invalid input. please enter a number.")
                if select_conversion >= 0 and select_conversion <= 2:
                    if select_conversion == 0:
                        print("You have exited the binary to decimal conversion area.")
                        break
                    elif select_conversion == 1:
                        binary = input("Enter your binary number:")
                        total = binary_or_decimal.binary_to_decimal(binary)
                        print(total)
                    elif select_conversion == 2:
                        decimal = input("Enter your decimal number:")
                        total = binary_or_decimal.decimal_to_binary(decimal)
                        print(total)
                    else:
                        print("please select a number from 0 to 2 as instructed.")
                        continue
        elif select_user == 3:
            print("Program Usage Guide \n" \
            "To use each conversion, enter the corresponding number in the program\n" \
            "kilometers to miles = 1 \t miles to kilometers = 2 \n" \
            "celsius to fahrenheit = 3 \t fahrenheit to celsius = 4 \n" \
            "grams to kilograms = 5 \t kilograms to grams = 6 \n" \
            "centimeters to meters = 7 \t meters to centimeters = 8 \n" \
            "meters to kilometers = 9 \t kilometers to meters = 10 \n" \
            "To exit, enter 0")


            while True:
                select_conversion = input("please enter the desired number according to the guide:")
                try:
                    select_conversion = int(select_conversion)
                except ValueError:
                    print("Invalid input. please enter a number.")
                    continue
                if select_conversion >= 0 and select_conversion <= 10:
                    Value = input("Enter the value you want to convert:")
                    if select_conversion == 0:
                        print("You have exited the binary to decimal conversion area.")
                        break
                    elif select_conversion == 1:
                        total = unit_converter.km_to_miles(Value)
                        print(total)
                    elif select_conversion == 2:
                        total = unit_converter.miles_to_km(Value)
                        print(total)
                    elif select_conversion == 3:
                        total = unit_converter.celsius_to_fahrenheit(Value)
                        print(total)
                    elif select_conversion == 4:
                        total = unit_converter.fahrenheit_to_celsius(Value)
                        print(total)
                    elif select_conversion == 5:
                        total = unit_converter.g_to_kg(Value)
                        print(total)
                    elif select_conversion == 6:
                        total = unit_converter.kg_to_g(Value)
                        print(total)
                    elif select_conversion == 7:
                        total = unit_converter.cm_to_m(Value)
                        print(total)
                    elif select_conversion == 8:
                        total = unit_converter.m_to_cm(Value)
                        print(total)
                    elif select_conversion == 9:
                        total = unit_converter.m_to_km(Value)
                        print(total)
                    elif select_conversion == 10:
                        total = unit_converter.km_to_m(Value)
                        print(total)
                else:
                    print("please select a number from 0 to 10 as instructed.")
                    continue




