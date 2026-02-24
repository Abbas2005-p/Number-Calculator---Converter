def Km_to_Mill(number):
    '''
    Docstring for Km_to_Mill
    convert kilometers to miles
    '''
    total = number * 0.621371
    return total

def Mill_to_Km(number):
    '''
    Docstring for Mill_to_Km
    convert miles to kilometers
    '''
    total = number * 1.60934
    return total

def Celsius_to_Fahrenheit(number):
    '''
    Docstring for Celsius_to_Fahrenheit
    convert celsius to fahrenheit   
    '''
    total = (number * 9.5)+32
    return total

def Fahrenheit_to_Celsius(number):
    '''
    Docstring for Fahrenheit_to_Celsius
    convert fahrenheit to celsius
    '''
    total = (number-32)*5.9
    return total

def G_to_Kg (number):
    '''
    Docstring for G_to_Kg
    convert grams to kilograms 
    '''
    total = number/1000
    return total

def Kg_to_G (number):
    '''
    Docstring for Kg_to_G
    convert kilograms to grams    
    '''
    total = number*1000
    return total

def Cm_to_M (number):
    '''
    Docstring for Cm_to_M
    convert centimeters to meters    
    '''
    total =number / 100 
    return total

def M_to_Cm (number):
    '''
    Docstring for M_to_Cm
    convert meters to centimeters    
    '''
    total = number * 100
    return total

def M_to_Km (number):
    '''
    Docstring for M_to_Km
    convert meters to kilometers    
    '''
    total = number / 1000
    return total

def km_to_M (number):
    '''
    Docstring for km_to_M
    convert kilometers to meters    
    '''
    total = number * 1000
    return total


def Unti_converter():
    '''
    Docstring for Unti_converter

    Using this function, you select one of the above  functions by entering a number.
    '''
    while True:
        print()
        person_number = (int(input("Enter the defined number for it to choose the type of conversion:")))
        if person_number == 0:
            print("Thanks you for using our service")
            break
        else:
            number = (float(input("Enter your number you want to conver:")))
            if person_number == 1:
                print(Km_to_Mill(number))

            elif person_number == 2:
                print(Mill_to_Km(number))

            elif person_number == 3:
                print(Celsius_to_Fahrenheit(number))

            elif person_number== 4:
                print(Fahrenheit_to_Celsius(number))

            elif person_number == 5:
                print(G_to_Kg(number))

            elif person_number == 6:
                print(Kg_to_G(number))

            elif person_number == 7:
                print(Cm_to_M(number))

            elif person_number == 8:
                print(M_to_Cm(number))

            elif person_number == 9:
                print(M_to_Km(number))

            elif person_number == 10:
                print(km_to_M(number))

            else:
                print("The number your entered is not valid. \t", "Please choose a number between 1 and 10. \t" , "To exit, type '0' ")
            continue

Unti_converter()