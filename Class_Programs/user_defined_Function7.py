def Addition(No1,No2):
    Result = 0
    Result =No1 + No2

    return Result

def Subtraction(No1,No2):
    Result = 0
    Result =No1 - No2

    return Result
def main():
    Value1=int(input("enter the first no:"))
    Value2=int(input("enter the Second  no:"))

    Ans = Addition(Value1,Value2)

    print("Additon is:",Ans)


    Ans = Subtraction(Value1,Value2)

    print("Subtraction is:",Ans)


if __name__ == "__main__":                   #strater   in every code we writr srater  to called main function 
    main()                        

