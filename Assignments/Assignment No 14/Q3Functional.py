"""
Write  a lambda function which accepts two nummbers and returns maximum number.
"""

CheckMaximum = lambda No1,No2: No1 if (No1 > No2) else No2


def main():
    No1 = int(input("Enter The First Number:"))
    No2 = int(input("Enter the Second Number:"))

    Ans =CheckMaximum(No1,No2)

    print("The Maximum Number is:",Ans)



if __name__ =="__main__":
    main()