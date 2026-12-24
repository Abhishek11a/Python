"""
Write a program Which Accepts one Number and prints its Factors
"""
def Factors(No):
    for i in range(1,No+1):
        if No% i ==0:
            print(i)
    return No


def main():
    Value = int(input("Enter the Number:"))

    Ans = Factors(Value)


if __name__ == "__main__":
    main()