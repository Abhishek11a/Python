
import arithmetic

def main():
    Value1   =int(input("Enter the First No:"))
    Value2  = int(input("Enter The Second No:"))


    Ans =  arithmetic.Addition(Value1,Value2)

    print("Addition is :",Ans)


    Ans =arithmetic.Subtraction(Value1,Value2)
    print("Subtraction is:",Ans)


if __name__ == "__main__":
    main()