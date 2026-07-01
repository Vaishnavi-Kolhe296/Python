#Student information system

print("-------Student Information System---------")

#Taking input
name = input("Enter name = ")
age = int(input("Enter age = "))
Branch = input("Enter Branch = ")
Marks = int(input("Enter Marks = "))

#Calculation
if Marks >= 40:
    result = "Pass"
else:
    result = "Fail"
    
#Display Details
print("\n===== STUDENT DETAILS =====")
print("Student Name = " , name)
print("Student Age = " , age)
print("Student Branch = " , Branch)
print("Student Marks = " , Marks)
print("Student Result = " , result)
