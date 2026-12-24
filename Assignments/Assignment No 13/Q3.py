"""
Write a program Which Accpets One Number And Check Whther it is perfect Number or Not
"""

def CheckPerfect(No):
    Sum =0 

    for i in range(1,No):
        if(No % i == 0):
            Sum = Sum + i
    if(Sum == No):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")


def main():
    No =int(input("Enter the Number:"))

    CheckPerfect(No)


if __name__ == "__main__":
    main()