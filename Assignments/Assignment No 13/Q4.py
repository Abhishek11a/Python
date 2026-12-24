"""
Write A Program Which Accpets one Number and print Binary Equivalent
"""

def Binaryeqivalent(No):
    Result = 0
    if No == 0:
        return 0
    while No > 0:
        Result = Result * 10 + (No % 2)
        No = No // 2
    return Result

def main():
    No =int(input("Enter the Number:"))

    Ans = Binaryeqivalent(No)

    print("Binary Equivalent:", Ans)



            
if __name__ == "__main__":
    main()