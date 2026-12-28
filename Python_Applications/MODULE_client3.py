import arithmetic  as AR
def main():
    Value1=int(input("enter the first no:"))
    Value2=int(input("enter the Second no:"))

    Ans =  AR.Addition(Value1,Value2)

    print("Additon is:",Ans)


    Ans = AR.Subtraction(Value1,Value2)

    print("Subtraction is:",Ans)


if __name__ == "__main__":                   #strater
    main()                        

