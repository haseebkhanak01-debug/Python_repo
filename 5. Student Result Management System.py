student = []

while True:
    name = input("Enter Your Name :")
    marks = int(input("Enter Your Marks :"))

    dict = {"Name" : name , "Marks" : marks}
    student.append(dict)

    add = input("Do You want add More Students? (Yes/No)")
    if add.lower() == "no":
        break

total_marks = 0

for s in student:
    total_marks = total_marks + s["Marks"]

average = total_marks / len(student)

top_student = student[0]

for s in student:
    if s["Marks"] > top_student["Marks"]:
        top_student = s

print("---Result---")
print(f"Total Student :{len(student)}")
print(f"Total Marks :{total_marks}")
print(f"Class Average :{average}")
print(f"Top Student :{top_student["Name"]}Marks :{top_student["Marks"]}")
