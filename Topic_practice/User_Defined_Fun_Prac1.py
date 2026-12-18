
def Cube(No):
    Result = 0
    Result = No * No * No

    return Result

def main():
    value = int(input("Enter the No:"))


    Ans = Cube(value)

    print("Cube of the no is:",Ans)


if __name__ == "__main__":
    main()