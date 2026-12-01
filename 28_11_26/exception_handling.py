try:
    age = int(input("Enter age:"))
    if age < 0:
        raise ValueError("Age cannot be begative !") # manual error trigger
    print(f"Valid age: {age}")
except ValueError as e:
    print(f"Error caught: {e}")
finally:
    print("Validation check complete.") # always executes1


# import datetime
# import datetime as dt
# from datetime import timedelta
# from datetime import timedelta,date

