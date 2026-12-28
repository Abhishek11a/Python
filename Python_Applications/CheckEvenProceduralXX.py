def ChecKEven(No):
    if (No % 2 == 0):
        return True
    else:
        return False


Result = ChecKEven(11)

if(Result == True):
    print("It is Even Number")
else:
    print("it is Odd Number")
