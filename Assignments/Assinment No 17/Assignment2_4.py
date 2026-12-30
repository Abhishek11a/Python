"""
Write a program Which Accepts one Number From User And Return Addition of Its Factors
"""
def Factors(No):
    Result = 0
    for i in range(1,No):
        if No % i == 0:
            Result =Result + i
    return Result


def main():
    No =int(input("Enter The Number:"))
    Ans =Factors(No)
    print("Addition of Factors of Given No is:",Ans)


if __name__ ==  "__main__":
    main()