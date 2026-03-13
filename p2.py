students=[

    {
        "name":"Ali",
        "age":22,
        "courses":[3.1,3.3,2.7]

    },
    {
        "name":"hamza",
        "age":22,
        "courses":[2.0,3.0,3.7]
    },
    
]

total=0
for student in students:
    
    total=sum(student["courses"])
    cgpa=total/3
    student["cgpa"]=cgpa


sorted_students=sorted(students,key=lambda x:x['cgpa'],reverse=True)

for student in sorted_students:
    print(f"Name is: {student['name']} cgpa is: {student['cgpa']}")


highest=max(students,key=lambda x:x['cgpa'])
lowest=min(students,key=lambda x:x['cgpa'])

print(f"{highest['name']}")
print(f"{lowest['name']}")