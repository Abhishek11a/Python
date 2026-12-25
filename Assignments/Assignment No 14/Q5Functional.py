"""
Write a lambda Function Which Accepts One Number  And Returns True If Number is Even Otherwise False
"""

CheckEven =lambda No : (No % 2 == 0)


def main():
    Value = int(input("Enter the Number:"))

    Result = CheckEven(Value)

    print(Result)


if __name__  == "__main__":
    main()