def CheckPrime(Data):
    if Data <=1:
        return False
    for i in range(2,Data):
        if Data  % i == 0:
            return False
    return True


