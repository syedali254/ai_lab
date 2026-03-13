

def get_grade_data(marks): # this func takes marks and returns grade and GPA of course according to policy
    
    if marks >= 90: return "A", 4.00
    elif marks >= 85: return "A-", 3.67
    elif marks >= 80: return "B+", 3.33
    elif marks >= 75: return "B", 3.00
    elif marks >= 70: return "B-", 2.67
    elif marks >= 65: return "C+", 2.33
    elif marks >= 60: return "C", 2.00
    elif marks >= 50: return "D", 1.00
    else: return "F", 0.00

student = {
    "name": "Ali Khan",
    "roll": "21P-0001",
    "dept": "Computer Science",
    "semester": 6,
    "courses": [ #list of Dict for containg data of 6 courses
        {"name": "Artificial Intelligence", "hr": 3, "marks": 88},
        {"name": "Database Systems", "hr": 3, "marks": 72},
        {"name": "Operating Systems", "hr": 3, "marks": 92},
        {"name": "Theory of Automata", "hr": 3, "marks": 64},
        {"name": "Computer Networks", "hr": 3, "marks": 81},
        {"name": "AI Lab", "hr": 1, "marks": 95}
    ]
}

print("="*60)
print(f"{'FAST NUCES ACADEMIC TRANSCRIPT':^60}")
print("="*60)
print(f"Name: {student['name']:<25} Roll No: {student['roll']}")
print(f"Dept: {student['dept']:<25} Semester: {student['semester']}")
print("-"*60)
print(f"{'Course Name':<25} {'Cr.Hr':<8} {'Marks':<8} {'Grade':<8} {'GPA':<8}")
print("-"*60)

total_weight = 0
total_credits = 0

#calculates weighted sem gpa by calulating weighted gpa of all courses based on crdt hrs
for c in student["courses"]:
    grade, gpa = get_grade_data(c["marks"])
    weighted_gpa = gpa * c["hr"]
    total_weight += weighted_gpa
    total_credits += c["hr"]
    
    print(f"{c['name']:<25} {c['hr']:<8} {c['marks']:<8} {grade:<8} {gpa:<8.2f}")

semester_gpa = total_weight / total_credits
print("-"*60)
print(f"{'SEMESTER GPA:':>50} {semester_gpa:.2f}")
print("="*60)