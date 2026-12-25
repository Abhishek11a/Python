"""
Write a lambda Function Which Accepts Three Numbers And Returns Largest Number
"""


CheckLargest=lambda No1,No2,No3:No1 if (No1 > No2 and No1>No3)else(No2 if  No2>No3 else No3) 
    

def main():
    No1 = int(input("Enter The First Number:"))
    No2 = int(input("Enter The Second Number:"))
    No3 = int(input("Enter The Third Number:"))

    Ans =CheckLargest(No1,No2,No3)
    print("Largest Number is :",Ans)



if __name__ == "__main__":
    main()