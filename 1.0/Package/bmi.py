def BMI():
    '''
    Docstring for BMI

    This function is calculator your BMI.
    First, it gets your weight, and then it gets yiour height.
    '''
    while True:
        first_ask = int(input("to go on = 1   , exit = 0"))
        if first_ask == 0:
            print("Exit")
            break
        elif first_ask == 1:
            weight = float(input("Enter your weight(kg):"))
            height = float(input("Enter your height(cm):"))


            main_height = height / 100
            totally = weight /(main_height * main_height) 
            print(totally)
            if totally < 18.5:
                print("You are underweight.")
                print(f"your BMI is {totally}")
            elif totally >= 18.5 and totally <= 24.9:
                print("Your weight is normal.")
                print(f"your BMI is {totally}")
            elif totally >= 25 and totally <= 29.9:
                print("You are overweight.")
                print(f"your BMI is {totally}")
            else:
                print("You are obese(pleas see a untritionist as soon as possible.)")
                print(f"your BMI is {totally}")

        else:
            print("you most enter 0 or 1 for start")
            continue


BMI()