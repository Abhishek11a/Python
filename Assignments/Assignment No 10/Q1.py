"""
Write a program which accepts one Number and Print Multiplication table of that Number
"""
def Multiplicationtable(No):
    for i in range (1,11):
        
        Result =No * i

        print(Result)

def main():
    No =int(input("Enter the Number:"))


    Ans = Multiplicationtable(No)


if __name__ == "__main__":
    main()