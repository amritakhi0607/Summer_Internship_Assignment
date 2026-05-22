def safe_divide(a,b):
    """
    DIVIDES TWO NUMBERS SAFELY 
    HANDLES DIVISION BY ZERO
    
    """

    try :
        x = a/b
        print(x) 
    except ZeroDivisionError:
        print("Cannot divide by zero")


    
try:
    a = int(input("Enter a number:"))
    b = int(input("Enter a number:"))
    safe_divide(a,b)
except ValueError:
    print("Use Digits, not letters")
    