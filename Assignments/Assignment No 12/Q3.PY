"""
Write A program Which Accepts Two Numbers and Prints addtion ,substraction,Multiplication and Division.

"""
def Addition(No1,No2):
    Result = 0
    Result = No1 + No2
    return Result
def Substraction(No1,No2):
    Result = 0
    Result = No1 - No2
    return Result
def Multiplication(No1,No2):
    Result = 0
    Result = No1 * No2
    return Result

def Division(No1,No2):
    Result = 0
    Result = No1 / No2
    return Result

def main():
    Value1 = int(input("Enter the First Number:"))
    Value2 = int(input("Enter The Second Number:"))

    Ans = Addition(Value1,Value2)
    print("Addition of the Two Number is:",Ans)

    Ans =Substraction(Value1,Value2)
    print("Substraction of the Two Numbers is:",Ans)

    Ans =Multiplication(Value1,Value2)
    print("Multiplication of the Two No is:",Ans)

    Ans =Division(Value1,Value2)
    print("Division of the Two Number is:",Ans)


if __name__ == "__main__":
    main()