def Binary_and_decimal():
    '''
    Docstring for Binary_and_decimal
    
    This function converts binary to decimal and vice versa.
    '''
    while True:
        first_ask = int(input("binary = 1 , decimal = 2 , Exit = 0:"))
        if first_ask == 0:      #Exit the program with the number 0
            print("Thanks you for using our service")
            break
        elif first_ask in (1 , 2):      #Get the main number for conversion, conditinoal on entering 1 or 2. 
            number = int(input("Enter your number:"))
            if first_ask == 1:          #convert binary number to decimal
                bit_binary=0
                count = -1
                temp = 0
                main_number = 0
                while number != 0:
                    bit_binary = number % 10
                    number = (number - bit_binary)//10
                    count +=1
                    if bit_binary == 1:
                        temp = 2**count
                        main_number += temp                         
                print( "main_number:" ,main_number)
                continue
            if first_ask == 2:          #convert decimal number to binary
                rezalt = ""
                main_number = ""
                remainder = str
                while number != 0:
                    remainder = str(number % 2) 
                    number = number // 2
                    rezalt += remainder
                for i in rezalt:
                    main_number = i + main_number
                print(main_number)    
        else:          #if the user enters anything other than the number 0 , 1 or 2...
            print("Enter 1 or 2 or 0 please")
            continue


Binary_and_decimal()
        