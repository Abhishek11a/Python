"""
Write A program Which Accepts one Number And Prints Square of that Number
"""


def Square(No):
    Result = 0
    Result = No *No
    return Result


def main():

    No = int(input("Enter the Number"))

    Ans =Square(No)

    print("Square of the given Number is:",Ans)

    
    

if __name__ == "__main__":
    main()