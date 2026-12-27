"""
Write A lambda Function Using filter() which accepts e list of strings and returns a list of strings having length greater than 5
"""
CheckLength=lambda ch:len(ch) >5

def filterX(Task,Elements):
    Result =[]

    for ch in Elements:
        ret =Task(ch)

        if (ret ==True):
            Result.append(ch)
    return Result


def main():
    Data =list()
    Size =int(input("Enter the Size of String:"))
    print("Please enter the Strings:")

    for i in range(Size):
        Ch =input()
        Data.append(Ch)

    print("User Enterd Data:",Data)

    FData =list(filterX(CheckLength,Data))
    print("Data After Filter:",FData)










if __name__ == "__main__":
    main()