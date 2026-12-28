def Addition(No1,No2):
    Result = None
    Result = No1 + No2
    return Result



def main():
    Ans =Addition(10,11)

    print("Addition is:",Ans)

    Ans=Addition(10.2,11.5)

    print(Ans)

    Ans = Addition("jay","ganesh")


if __name__ == "main__":
    main()