"""
Write a lambda Function using reduce which accepts a list of number and returns the minimum element
"""

CheckMinimum =lambda No1,No2:No1 if (No1<No2) else No2

def reduceX(Task,Elements):
    ret = Elements[0]
    for No in Elements:
        ret =Task(ret,No)
    return ret

def main():
    Data =list ()
    Size = int(input("Enter The Size Of Elements:"))
    print("Please Enter THE elements:")

    for i in range(Size):
        No =int(input())
        Data.append(No)

    print("User Enterd Data:",Data)

    
    RData =reduceX(CheckMinimum,Data)
    print("Data After Reduce:",RData)



if __name__ == "__main__":
    main()