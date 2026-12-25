"""
Write a  Lmabda Function Which Accepts Two Numbers AND Returns Multiplication
"""

Multiplication=lambda No1,No2: No1 * No2


def main():
    No1 =int(input("Enter The First Number:"))
    No2 =int(input("Enter The Second Number:"))

    Result =Multiplication(No1,No2)
    print("The Multiplication Of the Two Number is:",Result)



if __name__ == "__main__":
    main()