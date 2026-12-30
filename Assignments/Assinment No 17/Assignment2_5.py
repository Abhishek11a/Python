"""
Write a program Which Accepts one number for user and check whether number is prime or not
"""
def CheckPrime(No):
    Result =0
    if (No<=1):
        return 0
    elif(No==2):
        return 1
    else:
        for i in range(2,No):
            if(No % i == 0):
                return 0
        return 1

def main():
    No =int(input("Enter The Number:"))
    Ans =CheckPrime(No)

    print(Ans)

    if(Ans ==1 ):
        print("The No is prime Number")
    else:
        print("The No is NOT prime no")


if __name__ == "__main__":
    main()