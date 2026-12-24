"""
Write a Program Which Accepts one Number and Prints that Many Number in Reverse Order
"""
def Reverse(No):
    for i in range(No, 0, -1):
        print(i)

def main():
    Value = int(input("Enter the Number:"))

    Ans =Reverse(Value)


if __name__ == "__main__":
    main()