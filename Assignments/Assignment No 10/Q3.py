"""

write a program which accept number from user and return the factorial of that number.
"""

def Factorial(No):
    Factorial = 1
    for i in range (1,No+1):
        Factorial = Factorial * i
    return Factorial


def main():
    No =int(input("Enter the Number:"))

    Ans =Factorial(No)

    print("Factorial of the Given no is :",Ans)




if __name__ == "__main__":
    main()