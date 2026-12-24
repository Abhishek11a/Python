"""
Write A Program Which Accepts one Number and prints that many Numbers Starting From 1.
"""

def Display(No):
    for i in range(1,No+1):
        print(i)

def main():
    Value = int(input("Enter The Number:"))

    Ans = Display(Value)

if __name__ == "__main__":
    main()