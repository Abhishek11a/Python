"""
Write a Program Which Accept Number From User and Return Number of Digits in that Number.
Input:5187934     Output-7
"""

def Length(No):
    Result = 0
    while No != 0:
        No =No // 10 
        Result =Result +1
    return Result

def main():
    No =int(input("Enter the Number:"))

    Ans =Length(No)

    print("Count of Digit in the Number:",Ans)


if __name__ == "__main__":
    main()