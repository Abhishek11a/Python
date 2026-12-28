def main():
    Ans =0
    try:
        print("Enter First Number:")
        No1 =int(input())

        print("Enter second Number:")
        No2 =int(input())

        Ans =No1 / No2

        
    except ZeroDivisionError:
        print("Unable to Divide BY zero")
    except ValueError:
        print("Unable to Divide With Non Zero Integer")
    else:
        print("Division is:",Ans)
    
    print("Division is:",Ans)
if __name__ == "__main__":
    main()