"""
Write a program Which Accept Number from user and return addition of digits in that no
"""

def Addition(No):
    Result = 0

    while(No != 0):
        Digit =No %10
        Result =Result+Digit
        No = No //10
    
    return Result


def main():
    No = int(input("enter the  Number:"))

    Ans =Addition(No)
    print("Addition of Digits in that No is:",Ans)



if __name__ == "__main__":
    main()