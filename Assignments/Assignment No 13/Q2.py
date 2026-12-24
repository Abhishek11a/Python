"""
Write a program which Accepts Radius of Circle And Prints Area of Circle
"""

def Area(value):
    Result =0
    PI = 3.14
    Result = PI * value *value
    return Result


def main():
    value =int(input("Enter the Radius of Circle:"))

    Ans = Area(value)

    print("Area of the Circle is:",Ans)


if __name__ == "__main__":
    main()