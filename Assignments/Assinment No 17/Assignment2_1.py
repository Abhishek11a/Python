"""
Create on Module Named As Arithmetic Whic Contains 4 Functions As Add() for Addition,sub()for Substraction,Mult()For Multiplication and Div() For Division.All Function Accepts Two Parametres as Number and perform The Operation .Write Python Program Which call all the Fyunctions From Arithmetic Module By Accepting Thev parametres From User.
"""
from  Arithmetic import *

def main():
    value1= int(input("Enter The First Number:"))
    value2 =int(input("Enter The Second Number:"))

    Ans =Addition(value1,value2)
    print("Addition of the Two Number is:",Ans)


    Ans =Substraction(value1,value2)
    print("Substractionof the Two Number is:",Ans)

    Ans =Multiplication(value1,value2)
    print("Multiplicationof the Two Number is:",Ans)

    Ans =Division(value1,value2)
    print("Division of the Two Number is:",Ans)


if __name__ == "__main__":
    main()