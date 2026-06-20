"""try:
    # Code that may raise an exception
except SomeExcept ionType as e:
    #Code to handle the exception
eLse:
    # Code to run if no exception is raised
finally:
    #Code that runs regardless of whether an exception is raised or not"""

"""try:
    result = 10/0
except ZeroDivisionError as e:
    print(f"Erroe {e}")
else:
    print("Divison")
finally: 
    print("cleanup code")"""

try:
    number = int("abc")
except TypeError as e:
    print(f"The error is {e}")
except ValueError as e:
    print(f" error as e")
else:
    print("number converted")
finally:
    print("suck my balls")