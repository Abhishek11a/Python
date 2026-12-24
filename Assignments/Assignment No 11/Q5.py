"""
Write a Program which Accepts One Number and Checks Whether it is palindrome or not
"""
def CheckPalindrome(No):
    original = No
    count = 0
    while(No>0):
        Digit = No % 10
        count = count*10 +Digit
        No =No //10
    
    if(original ==count):
        print("The number is palindrome")
    else:
        print("The number is not palindrome")
    


def main():
    No =int(input("Enter the Number:"))

    Ans =CheckPalindrome(No)



if __name__ == "__main__":
    main()