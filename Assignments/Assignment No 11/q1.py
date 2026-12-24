"""
Write a program which accepts one number and checks whetr it is prime or Not.

"""

def CheckPrime(No):
    Result = 0

    if( No <=1):
        return 0
    elif(No==2):
        return 1
    else:
        for i in range (2,No):
            if(No %i == 0):
                return 0
            
        return 1



def main():
    No = int(input("Enter the Number"))
    Ans =CheckPrime(No)
    if(Ans == 1):
        print("The number is prime Number")
    else:
        print("The number is not prime Number")


if __name__ == "__main__":
    main()