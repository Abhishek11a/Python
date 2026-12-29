"""
Write a program which display first 10 even Numbers on the Screen
"""
def PrintEven(No):
    for i in range(1,No+1):
        print(i*2 ,end =" ")
        

def main():
    No = 10

    PrintEven(No)


if __name__ == "__main__":
    main()