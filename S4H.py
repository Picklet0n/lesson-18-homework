try:
    n = int(input("Please enter the number of pets you have here: "))
except ValueError as a:
    print(a)

try:
    if n < 0:
        print("You cannot have a negative number of pets.")
    elif n % 2 == 0:
        print("The number of pets you have is even.")
    else:
        print("The number of pets you have is odd.")
except:
    pass
