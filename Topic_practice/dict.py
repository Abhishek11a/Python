student={
   "Name" :"abhishek",
    "Age" : 24,
    "Marks":89
}

print(student["Name"])    #Access the specific Data only

print(student["Age"])

print(student["Marks"])

student["Age"]=23
print(student)            #Update the Data


student["City"]="Pune"
print(student)           #Add 


del student["Marks"]
print(student)