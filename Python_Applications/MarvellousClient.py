
CheckEven= lambda No:(No %2 ==  0)

Increment = lambda No : No +1

Addition = lambda A,B : A+B


def filterX(Task,Elements):
    Result =[]

    for No in Elements:
        Ret =Task(No)

        if(Ret == True):
            Result.append(No)

    return Result

def mapX(Task,Elements):
    Result =[]

    for No in Elements:
        Ret =Task(No)

        Result.append
    return Result

 # [3,5,7,9]
def reduceX(Task,Elements):
    Ret = 0

    for No in Elements:
        Ret =Task(Ret,No)
    return Ret


def main():

    Data = [1,2,3,4,5,6,7,8,9]
    
    print("Input data : ",Data)
     
    FData = list(filterX(CheckEven, Data))
    
    print("Data after filter : ",FData) # 2,4,6,8
    
    MData = list(mapX(Increment, FData))
    
    print("Data after map : ",MData)    # 3,5,7,9
    
    RData = reduceX(Addition,MData)
    
    print("Data after reduce : ",RData)

if __name__ == "__main__":
    main()