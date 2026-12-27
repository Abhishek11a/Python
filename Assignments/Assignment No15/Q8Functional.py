"""
Write a Lambda Function using filter () which accepts  a list of numbers and returns a list of numbers divisible by both3 and 5
"""

CheckDivisibility = lambda No:(No % 3 == 0 and No %5 == 0)
           
def filterX(Task,Elements):
    Result = []
    for No in Elements:
        Ret =Task(No)

        if (Ret == True):
            Result.append(No)

    return Result


def main():
    Data = list()
    Size = int(input("Enter the Size of Elemnets :"))
    print("please Enter the Elements:")

    for i in range(Size):
        No =int(input())
        Data.append(No)
        
    print("User Enterd Data:",Data)

    FData =list(filterX(CheckDivisibility,Data))
    print("Data After Filter:",FData)


if __name__ ==  "__main__":
    main()