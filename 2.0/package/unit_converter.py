def km_to_miles(number):
    '''
    convert kilometers to miles
    '''
    try:
        number = float(number)
    except ValueError:
        raise ValueError("Invalid input. please enter a number.")
    if number <= 0:
        raise ValueError("The entered value cannot be zero or negative.")
    total = number * 0.621371
    return total
def miles_to_km(number):
    '''
    convert miles to kilometers
    '''
    try:
        number = float(number)
    except ValueError:
        raise ValueError("Invalid input. please enter a number.")
    if number <= 0:
        raise ValueError("The entered value cannot be zero or negative.")
    total = number * 1.60934
    return total


def celsius_to_fahrenheit(number):
    '''
    convert celsius to fahrenheit   
    '''
    try:
        number = float(number)
    except ValueError:
        raise ValueError("Invalid input. please enter a number.")
    total = (number * 1.8)+32
    return total
def fahrenheit_to_celsius(number):
    '''
    convert fahrenheit to celsius
    '''
    try:
        number = float(number)
    except ValueError:
        raise ValueError("Invalid input. please enter a number.")
    total = (number-32)/1.8
    return total


def g_to_kg (number):
    '''
    convert grams to kilograms 
    '''
    try:
        number = float(number)
    except ValueError:
        raise ValueError("Invalid input. please enter a number.")
    if number <= 0:
        raise ValueError("The entered value cannot be zero or negative.")
    total = number/1000
    return total
def kg_to_g (number):
    '''
    convert kilograms to grams    
    '''
    try:
        number = float(number)
    except ValueError:
        raise ValueError("Invalid input. please enter a number.")
    if number <= 0:
        raise ValueError("The entered value cannot be zero or negative.")
    total = number*1000
    return total


def cm_to_m (number):
    '''
    convert centimeters to meters    
    '''
    try:
        number = float(number)
    except ValueError:
        raise ValueError("Invalid input. please enter a number.")
    if number <= 0:
        raise ValueError("The entered value cannot be zero or negative.")
    total =number / 100 
    return total
def m_to_cm (number):
    '''
    convert meters to centimeters    
    '''
    try:
        number = float(number)
    except ValueError:
        raise ValueError("Invalid input. please enter a number.")
    if number <= 0:
        raise ValueError("The entered value cannot be zero or negative.")
    total = number * 100
    return total


def m_to_km (number):
    '''
    convert meters to kilometers    
    '''
    try:
        number = float(number)
    except ValueError:
        raise ValueError("Invalid input. please enter a number.")
    if number <= 0:
        raise ValueError("The entered value cannot be zero or negative.")
    total = number / 1000
    return total
def km_to_m (number):
    '''
    convert kilometers to meters    
    '''
    try:
        number = float(number)
    except ValueError:
        raise ValueError("Invalid input. please enter a number.")
    if number <= 0:
        raise ValueError("The entered value cannot be zero or negative.")
    total = number * 1000
    return total




   