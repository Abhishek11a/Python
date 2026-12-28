def filterX(Task,Elements):
    Result =[]

    for No in Elements:
        Ret =Task(No)

        if(Ret == True):
            Result.append(No)

    return Result

def mapx(Task,Elements):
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
