class Student:
    def __init__(self,name,id):
        self.name=name
        self.id=id


lab_students=[]

size=int(input("Enter students to add: "))
for i in range(size):
    name=input("Enter name: ")
    id=input("Enter id: ")
    lab_students.append(Student(name,id))

for s in lab_students:
    print(f"Student name: ",s.name,": Student id: ",s.id)