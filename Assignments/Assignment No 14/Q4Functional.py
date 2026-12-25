"""
Write  a lambda function which accepts two nummbers and returns minimum number.
"""

Checkminimum = lambda No1,No2: No1 if (No1< No2) else No2

def main():
    No1 = int(input("enter the First Number:"))
    No2 = int(input("Enter The Second Number:"))

    Ans =Checkminimum(No1,No2)

    print("The Minimum Number is:",Ans)


if __name__ == "__main__":
    main()