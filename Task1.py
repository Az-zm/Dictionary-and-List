# creating a dictionary with student and their marks
result = {"Azm":88,"Rohit":42,"Akshay":92,"Shahid":99}
# taking user input
sname = input("Enter student's name: ")
# using the inbuilt dictionary loop
if sname in result:
    print(f"{sname}'s marks: {result[sname]}")
else:
    print("Student not available")        