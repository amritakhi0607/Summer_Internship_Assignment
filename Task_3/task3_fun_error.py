def safe_divide(a, b):

    """
    Safely divides two numbers.
    Handles division by zero
    and invalid inputs.
    """

    try:

        result = a / b

        print(f"\nResult: {result}")

    except ZeroDivisionError:

        print("\nError: Cannot divide by zero")

    except TypeError:

        print("\nError: Invalid input type")

print("When the numbers are 999 and 9: ")
safe_divide(999, 9)
print("When the numbers are 999 and 0: ")
safe_divide(999, 0) 
print("When the numbers are 999 and 'hello': ")
safe_divide(999, "hello")