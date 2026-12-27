#Serial Processing
def Add(A,B):
    
    Ans = A+B
    print("Addition is :",Ans)

def Sub (A,B):
    
    Ans = A-B
    print("Susbtraction is:",Ans)

def main():
    print("Main thread Started")

    Add(11,10)

    Sub(11,10)
    

    print("Main thread Terminated")
if __name__ =="__main__":
    main()