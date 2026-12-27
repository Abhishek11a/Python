"""
Write a lambda Function using reduce which accepts a list of number and returns the maximum element
"""
CheckMaximum = lambda No1,No2:No1 if (No1 > No2) else No2
    

def reduceX(Task,Elements):
    Ret = 0
    for No in Elements:
        Ret =Task(Ret,No)
    return Ret

def main():
    Data = list()
    size =int(input("Enter The Size Of Elements:"))
    print("Please Enterd the Number of Elements:")

    for i in range(size):
        No=int(input())
        Data.append(No)
    print("User Enterd Data:",Data)

    RData =reduceX(CheckMaximum,Data)
    print("Data After Reduce:",RData)


if __name__ == "__main__":
    main()