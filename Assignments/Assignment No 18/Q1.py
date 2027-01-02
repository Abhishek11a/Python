"""
Write a program which accept N numbers Form User and store it into list.Return addition all Elemnets from that list.
Input:Number of Elements:6
Input Elements:13  5  45  7  4  56
Output : 130

"""
def Addition(Data):
    result = 0
    for no in Data:
        result =result + no
    return result
    

def main():
    Data = []
    Size =int(input("Enter the Size of list:"))
    print("Please Enter The elemntes of the list:")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Ans =Addition(Data)
    print("Addition of the all elements in the list is:",Ans)



if __name__ =="__main__":
    main()