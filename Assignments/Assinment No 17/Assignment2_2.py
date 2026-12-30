"""
Write A Program which Accepts one Number And Dispaly below Pattern

"""
def DisplayStars(No):
    for i in range(1,No+1):
        print("*****")



def main():
    No = int(input("Enter the Number"))

    Ans =DisplayStars(No)



if __name__ == "__main__":
    main()