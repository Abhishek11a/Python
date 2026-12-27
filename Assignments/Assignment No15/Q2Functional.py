"""
Write a lambda Function using Filter() Which Accepts A list of Numbers And Returns a List of Even Numbers
"""

CheckEven = lambda No:(No % 2 == 0)

def main():
    Data= []
    Size =int(input("Enter The Size of Elemnts:"))
    print("Please Enter The Number Of Elements:")

    for i in range(Size):
        No=int(input())
        Data.append(No)
    print("User Enterd Data:",Data)

    FData=list(filter(CheckEven,Data))
    print("Data After filter:",FData)


if __name__ == "__main__":
    main()