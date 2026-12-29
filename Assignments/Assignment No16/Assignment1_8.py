"""
Write a program which accept a number from user and print that number of "*" on screen.
"""
def DisplayStars(No):
    for i in range(No):
        print("*",end="")

def main():
    No = int(input("Enter the Number:"))
    Ans =DisplayStars(No)


if __name__ == "__main__":
    main()