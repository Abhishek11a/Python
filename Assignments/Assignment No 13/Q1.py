"""
Write a Program Which Accepts Length And Widthof Rectangle And prints Area
"""

def Area(Length,Width):
    Result = 0
    Result = Length * Width

    return Result


def main():
    Length =int(input("Enter the Length of Rectangle:"))

    Width =int(input("Enter the Width of the Rectangel:"))

    Result =Area(Length,Width)

    print("Area of Rectangle is:",Result)



if __name__ == "__main__":
    main()