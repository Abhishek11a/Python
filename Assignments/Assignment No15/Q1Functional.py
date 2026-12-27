""""
Write a lambda Function Using map() which accepts a list of number and returns a list of squares of each number

"""

CheckSquare= lambda No:(No * No)

def main():
    Data = []

    Size = int(input("Enter number of elements : "))

    print("Please enter the elements : ")

    for i in range(Size):
        No =int(input())
        Data.append(No)
    print("User Enterd Data:",Data)

    MData =list(map(CheckSquare,Data))
    print("Data After Map:", MData)



if __name__ =="__main__":
    main()