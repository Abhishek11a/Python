"""
Write a Program Which Accept One Number And Dispaly Below Pattern 
"""
def DisplayStars(No):
    for i in range(1,No+1):

        for j in range(1,No- i+2):
            print("*",end =" ")
        print()
        


def main():
    No =int(input("Enter the Number:"))
    DisplayStars(No)


if __name__ == "__main__":
    main()