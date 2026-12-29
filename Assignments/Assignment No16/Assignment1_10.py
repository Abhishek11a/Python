"""
Write A Program Which Accept Name From User And Display of its Name.

"""
def CheckLength(Name):
    print(len(Name))


def main():
    Name =input("Enter the Name:")
    Ans =CheckLength(Name)
    

if __name__ =="__main__":
    main()