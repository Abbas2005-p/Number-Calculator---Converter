def bmi(height , weight):
    '''
        Calculate Body Mass Index (BMI).

        This function takes a person's height and weight and returns their BMI value.

        Parameters:
        - height (float or int): Height in centimeters.
        - weight (float or int): Weight in kilograms.

        Raises:
        - ValueError: If height or weight is not a number, or if they are zero or negative.
    '''
    try:
        height = float(height)
        weight = float(weight)
    except ValueError:
        raise ValueError("Invalid input. please enter a number.")
    if height <= 0 or weight <= 0:
        raise ValueError("Your weight or height cannot be negative or zero.")


    main_height = height / 100
    totally = weight /(main_height * main_height) 
    
    if totally < 18.5:
        return f"your BMI is {totally}"
    elif totally >= 18.5 and totally <= 24.9:
        return f"your BMI is {totally}"
    elif totally >= 25 and totally <= 29.9:
        return f"your BMI is {totally}"
    else:
        return f"your BMI is {totally}"




