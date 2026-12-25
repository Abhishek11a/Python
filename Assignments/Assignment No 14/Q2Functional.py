"""
Write a lambda Function which Accepts one Number And Return Cube of that Number
"""
Cube=lambda No:( No*No*No)

def main():
    No =int(input("Enter the Number:"))

    Ans =Cube(No)

    print("Cube of the Given Number is:",Ans)

if __name__ =="__main__":
    main()