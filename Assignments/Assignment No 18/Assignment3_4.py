"""
write a program which accept N numbers from user and Store it into List .Accept onre another Number From User and Return Frequency of that Number From List
Input Elements : 13  5  45  7  4 56  5  34  2  5 65
"""

def Frequency(Data,Search):
    Frequency =0
    for No in Data:
        if No == Search: 
            Frequency =Frequency + 1
    return Frequency


def main():
    Data = list()
    Size =int(input("Enter The Size of list:"))
    print("please Enter the Elements:")

    for i in range(Size):
        No =int(input())
        Data.append(No)

    Serach =int(input("Enter The Number to Search :"))

    print("Frequency of the Number is in List is :",Frequency(Data,Serach))

   

if __name__ == "__main__":
    main()