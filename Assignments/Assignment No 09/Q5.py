"""
Write a program Which Accepts a one Number And checks Whether it is divisible by 3 and 5
"""

def Checkwhether(No):
    
    if((No%3==0)and(No%5==0)):
        print("The Number is Divisible by 3 and 5")
    else:
        print("The Number is Not Divisible by 3 and 5")


def main():
    No =int(input("Enter the Number :"))

    Ans =Checkwhether(No)





if __name__ == "__main__":
    main()