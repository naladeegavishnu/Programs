name = input("Please enter your name?  ")
age  = int(input("How old are you, {0}?  ".format(name)))

if age >= 18 and age <= 30:
    print("Welcome to the club {0}".format(name))
else:
    print("Sorry get out")
