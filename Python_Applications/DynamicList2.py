def Summation(Values):
    print("Values from Summation Function:",Values)
    



def main():
    Data = []

    Size = int(input("Enter The Number of Elements:"))

    print("Please Enter the Elements:")

    for i in range(Size):
        No = int(input())

        Data.append(No)

    Summation(Data)


if __name__ == "__main__":
    main()