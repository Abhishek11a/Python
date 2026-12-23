"""
Write A program which contains one Function ChkGreater() that accepts two Number And prints the Grater Number
"""
def ChkGreater(No1,No2):
    if (No1 > No2):
        print(" Grater number is:",No1)
    else:
        print(" Grater number is:",No2)



def main():
    
    No1 = int(input("Enter the First Number:"))

    No2 = int(input("Enter the Second Number:"))

    
    ChkGreater(No1, No2)



if __name__ == "__main__":
    main()