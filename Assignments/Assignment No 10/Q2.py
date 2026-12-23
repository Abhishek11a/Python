"""
write a program which accept number from user and return the sum of all natural numbers upto that number.
"""

def SumNatural(No):
    Sum = 0
    for i in range(1,No+1):
        Sum = Sum + i

    return Sum


def main():
    No = int(input("Enter The Number:"))

    Ans =SumNatural(No)


    print("Sum of Natural Numbers upto",No,"is:",Ans)





if __name__ == "__main__":
    main()