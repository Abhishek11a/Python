"""
Write a lambda Function Using Filter() which accepts a list of number and returns the count of even numbers
"""
CheckEven=lambda No:(No % 2 == 0)
CountEven = lambda a,b: a + 1

def filterX(Task,Elements):
    Result =[]

    for No in Elements:
        Ret =Task(No)

        if(Ret == True):
            Result.append(No)
    return Result

def reduceX(Task,Elements):
    Ret = 0

    for No in Elements:
        Ret =Task(Ret,No)
    return Ret

def main():
    Data =[]
    Size =int(input("Enter the Size of Elements:"))
    print("Please Enterd The Elements:")

    for i in range(Size):
        No =int(input())
        Data.append(No)
    print("User Enterd Data:",Data)

    FData =list(filterX(CheckEven,Data))
    print("Data After Filter:",FData)

    RData =(reduceX(CountEven,FData))
    print("Data After Reduce:",RData)

if __name__ == "__main__":
    main()