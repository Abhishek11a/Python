"""
Write a Program which accept N numbers From User and Store it into List.Return Maximum Number From that list
Input Elements: 13  5  45  7  4  56  34
Output :56
"""

def CheckMaximum(Data):
    Result = Data[0]
    for No in Data:
        if No > Result:
            Result = No
    return Result

def main():
    Data = []
    Size = int(input("Enter the Size ofthe List:"))
    print("Please Enter The elements :")

    for i in range(Size):
        No =int(input())
        Data.append(No)

    Ans =CheckMaximum(Data)
    print("Maximun Number From the list is :",Ans)

    
if __name__ == "__main__":
    main()