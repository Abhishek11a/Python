"""
Write a program which Accept Number From User AND Check Whether that Number is Positive OR Negative OR zero
"""

def CheckNumber(No):
    if(No > 0):
        print("Positive Number")
    elif(No < 0):
        print("Negative Number")
    else:
        print("Zero")


def main():
    No =int (input("Enter the Number:"))

    Ans=CheckNumber(No)


if __name__ == "__main__":
    main()