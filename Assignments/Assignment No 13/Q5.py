"""
Write A program Which Accepts Marks And Displays grade
"""
def Display(Marks):
    if(Marks >75):
        print("Distinction")
    elif(Marks >= 60):
        print("First Class")
    elif(Marks >= 50):
        print("Second Class")
    else:
            print("Fail")

def main():
    Marks =int(input("Enter The Marks:"))
    Display(Marks)


if __name__ == "__main__":
    main()