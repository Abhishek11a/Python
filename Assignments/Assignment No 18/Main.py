"""
Write a program which accepts N number From user and store it into list .Return Addition Of All Prime Numbers From that list .Main python File Accpets N numbers from user and Pass each Number to CheckPrime() function which is part of our user defined module named as MarvellousNum.py() Function which is part of our user defined Module named as Marvellous Num.Name of the Function From Main Python should be lisTPrime()
"""


from MarvellousNum import CheckPrime

def listPrime(Data):
    Sum =0
    for no in Data:
        if CheckPrime(no)==True:
            Sum =Sum + no
    return Sum

def main():
    Data =list()
    Size =int(input("Enter The Size of the Elements:"))

    print("Please Enter The Elements")

    for i in range(Size):
        No =int(input())
        Data.append(No)

    Ans =listPrime(Data)
    print("Addition of all Prime Numbers From List is :",Ans)




if __name__ == "__main__":
    main()    