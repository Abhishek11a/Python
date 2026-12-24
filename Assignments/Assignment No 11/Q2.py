"""
Write a Program Which Accepts one Number And Prints Counts of Digits in that Number
"""
def Display(No):
    count = 0
    while No >0:
        No =No //10
        count =count +1
    return count
            

def main():
    No =int(input("Enter the Number:"))

    Ans=Display(No)

    print("Conts of the digit in this no is:",Ans)



if __name__ == "__main__":
    main()