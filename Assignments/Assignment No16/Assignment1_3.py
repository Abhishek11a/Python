""""
Write a program which contains one function named as Add() which accepts Two Numbers From User And Return Addition of thet Two Numbers
"""

def Add(No1,No2):
    Result =0
    Result = No1 + No2
    return Result

def main():
    No1 =int(input("Enter The Fist Number:"))
    No2 =int(input("Enter The Second Number:"))

    Ans = Add(No1,No2)

    print("Addition of the Two Number is:",Ans)


if __name__ == "__main__":
    main()









