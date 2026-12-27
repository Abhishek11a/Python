"""
Write a lambda Function Using reduce() which accepts a list of numbers and  returns thre product of all elements
"""

Product = lambda a,b : a *b 

def reduceX(Task ,Elements):
    Ret = 1

    for No in Elements:
        Ret =Task(Ret,No)
    return Ret


def main():
    Data =[]
    Size =int(input("Enter the size of Data"))
    print("Please Enter The Elements:")

    for i in range(Size):
        No =int(input())
        Data.append(No)
    print("User Enterd Data:",Data)

    RData =reduceX(Product,Data)
    print("Data After Reduce",RData)


if __name__ == "__main__":
    main()