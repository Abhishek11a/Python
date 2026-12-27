"""
Write a lambda Function Using reduce() which accepts a list of numbers and returns the addtion of all elements
"""
Addition = lambda A, B: A + B

def reduceX(Task,Elements):
    ret = 0

    for No in Elements:
        ret =Task(ret,No)
    return ret

def main():
    Data =[]
    size =int(input("Enterd the Size Of Elemnts:"))
    print("Please  Enterd The Number Of elements:")

    for i in range(size):
        No =int(input())
        Data.append(No)

    print("User Enterd Data:",Data)

    RData =(reduceX(Addition,Data))
    print("Data After Reduce:",RData)


if __name__ == "__main__":
    main()