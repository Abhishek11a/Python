"""
Write A program which Acceptb one Number From User And Return its Factorial
"""

def Factorial(No):
    Result= 1
    for i in range(1,No+1):
        Result =Result *i
    return Result

def main():
    No =int(input("Enter The Number:"))
    Ans =Factorial(No)
    print("Factorial of the Given No is:",Ans)


if __name__ == "__main__":
    main()