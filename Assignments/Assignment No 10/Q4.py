"""
Write a program which accepts one number and prints all even number till that number
"""
def FindEven(No):
    
    for i in range(1,No+1):
        if (i % 2 == 0):

            print(i)



def main():
    No = int (input("Enter the Number:"))

    Ans = FindEven(No)



if __name__ == "__main__":
    main()