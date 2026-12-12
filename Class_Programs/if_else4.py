
Age =int(input("Enter Your Age:"))

if((Age >= 0) and (Age <=10)):
    print("Tickit price:FREE")
elif((Age>=11)and(Age<=40)):
    print("Tickit price:1000")
elif((Age>=41)and(Age<=65)):
    print("Tickit price:700")

else:
    print("Tickit price:500")

