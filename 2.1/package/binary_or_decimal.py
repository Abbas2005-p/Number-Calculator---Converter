def binary_to_decimal(binary_number):
    '''
    :With this program, you enter a binary number and convert it to a decimal number.
    '''
    try:
        binary_number = int(binary_number)   
    except ValueError:
        return "Invalid input. please enter a number."
    if binary_number < 0:
        return"Number cannot be negative."      
    bit_binary = 0
    count = -1
    temp = 0
    total_number = 0
    while binary_number != 0:
        bit_binary = binary_number % 10
        binary_number = (binary_number - bit_binary)//10
        count +=1
        if bit_binary != 0 and bit_binary != 1:   
            return "Binary numbers are made of 0 and 1. please use only 0 and 1."
        else:
            if bit_binary == 1:
                temp = 2 ** count
                total_number += temp                         
    return f"total number is : {total_number}" 
def decimal_to_binary(decimal_number):
    '''
    :With this program, you enter a decimal number and convert it to a binary number.
    '''
    try:
        decimal_number = int(decimal_number)
    except ValueError:
        return "Invalid input. please enter a number."
    if decimal_number <= 0:
        return"Number cannot be negative or zero."
    
    rezalt = ""
    finally_number = ""

    while decimal_number != 0:
        remainder = str(decimal_number % 2) 
        decimal_number = decimal_number // 2
        rezalt += remainder
    for i in rezalt:
        finally_number = i + finally_number    
    return f"Your binary number is {finally_number}"










