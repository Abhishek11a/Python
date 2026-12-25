"""
Write a lambda Function Which Accepts Two Numbers And Returns Addition.
"""

Addition=lambda a,b: a + b


def main():
    No1 = int(input("Enter The First Number:"))
    No2 = int(input("Enter The Second Number:"))

    Ans = Addition(No1,No2)
    print("Addition of the Two Number is:",Ans)



if __name__ == "__main__":
    main()