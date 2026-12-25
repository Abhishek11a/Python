"""
Write a lambda Function Which Accepts one number and Returns True if Number is Odd Otherwise False
"""

CheckOdd = lambda No : (No % 2 == 1 )
    

def main():
    Value = int(input("Enter The First Number:"))

    Result =CheckOdd(Value)

    print("The Odd Number is:",Result)


if __name__ == "__main__":
    main()