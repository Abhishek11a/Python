from arithmetic import Addition,Subtraction
def main():
    Value1=int(input("enter the first no:"))
    Value2=int(input("enter the first no:"))

    Ans = Addition(Value1,Value2)

    print("Additon is:",Ans)


    Ans = Subtraction(Value1,Value2)

    print("Subtraction is:",Ans)


if __name__ == "__main__":                   #strater
    main()                        

