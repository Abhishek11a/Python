"""
Write a lambda Function which accepts onre Number and returns Square of that No
"""
Square =lambda No:(No*No)

def main():
    No = int(input("Enter the Number:"))
    Ans= Square(No)

    print("Square of the Given Number is:",Ans)



if __name__ == "__main__":
    main()