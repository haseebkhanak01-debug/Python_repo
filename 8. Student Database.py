class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def file_string(self):
        return f"{self.name},{self.marks}\n"

name = input("Enter Name :")
marks = int(input("Enter Marks :"))

new_student = Student(name,marks)

file = open("Note.txt","a")
file.write(new_student.file_string())
file.close()

print("Data saved")

file = open("Note.txt","r")
read = file.read
print(read())
file.close()