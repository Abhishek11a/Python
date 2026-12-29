"""
Write a Program Which Contains One Function That Accept one Number From User and Returs True if Number is Divisible by 5 otherwise return False.
"""
def Check(No):
    if (No % 5 == 0):
        return True
    else:
        return False


def main():
    No = int(input("Enter The Number:"))

    Ans =Check(No)
    print("The NO is Divisible by 5:",Ans)
if __name__ =="__main__":
    main()