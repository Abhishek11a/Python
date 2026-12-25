"""
Write A lambda Function Which Accepts one Number and Return True if Divisible by 5
"""


CheckDivisibility= lambda No: (No % 5 == 0)

def main():
    Value =int(input("Enter The Number:"))

    Result =CheckDivisibility(Value)

    print(Result)


if __name__ == "__main__":
    main()