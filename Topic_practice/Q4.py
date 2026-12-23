"""
Write a program which accepts one number and prints all even number till that number
"""
def FindEven(No):
    Count = 0
    for i in range(1,No+1):
        if (i % 2 == 0):

            Count =Count + i
    return Count



def main():
    No = int (input("Enter the Number:"))

    Ans = FindEven(No)

    print("all the even no from upto",No,"is",Ans)











if __name__ == "__main__":
    main()