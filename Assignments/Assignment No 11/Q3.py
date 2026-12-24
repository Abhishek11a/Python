"""
Write a Program Which Accepts One Number and Prints Sum of Digits
"""

def Sum(No):
    count = 0

    while No > 0:
        Digit = No % 10
        count = count + Digit
        No = No // 10

    return count

    


def main():
    No= int(input("Enter the Number:"))

    Ans=Sum(No)

    print("The tOtal Sum of Digits is:",Ans)

    

if __name__ == "__main__":
    main()
