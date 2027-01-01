"""
Write a Program which accept N numbers From User and Store it into List.Return Maximum Number From that list
Input :Number of Elements: 4
Input Elements : 13 5 45 7
Output : 5
"""


def CheckMinimum(Data):
    Result =Data[0]
    for No in Data:
        if No < Result:
            Result = No
    return Result


def main():
    Data =[]
    Size =int(input("Please Enter the Size Of Elemnts:"))
    print("Please Enter Elements :")

    for i in range(Size):
        No =int(input())
        Data.append(No)

    Ans = CheckMinimum(Data)
    print("Minimum Number From The List is :",Ans)


if __name__ == "__main__":
    main()




















