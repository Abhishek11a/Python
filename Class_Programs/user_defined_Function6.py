def Addition(No1,No2):
    Result = 0
    Result =No1 + No2
    return Result

def main():
    Value1=int(input("enter the first no:"))
    Value2=int(input("enter the first no:"))

    Sum = Addition(Value1,Value2)

    print("Additon is:",Sum)

if __name__ == "__main__":                  # in every time we write start function in code
    main()
