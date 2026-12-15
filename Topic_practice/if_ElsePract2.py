print("Enter the Marks:")
Marks =int(input())

if (Marks>=90) and (Marks<=100):
    print("Grade A")

elif(Marks>=75)  and (Marks<89):
    print("Grade B")

elif(Marks >= 60) and (Marks <74):
    print("Grade C")

elif(Marks >= 35)  and(Marks <39):
    print("Grade D")

else:
    print("Fail")