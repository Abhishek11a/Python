"""
Write A Program Which Accepts one Character and Checks Whether it is Vowel or Consonant.
"""

def CheckCharacter(ch):
    if ch == "a" or ch == "e" or ch == "i" or ch =="o" or ch =="u":
        print("Vowel")
    elif ch == "A" or ch == "E" or ch == "I" or ch =="O" or ch =="U":
        print("Vowel")
    else:
        print("Consonant")

def main():
    Ch = input("Enter the Single Character:")

    Ans = CheckCharacter(Ch)



if __name__ == "__main__":
    main()