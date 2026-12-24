"""
Write a Program Which Accepts oNE number and prints Reverse of that Number

"""
def Reverse(No):
    count = 0

    while (No > 0):
        Digit = No% 10

        count = count*10 +Digit
        No = No // 10
    
    return count


def main():
    
    No = int(input("Enter the Number:"))

    Ans = Reverse(No)
    print(Ans)


if __name__ == "__main__":
    main()