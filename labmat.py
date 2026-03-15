

students={
    "name":"Ali",
    "age":22,
    "cgpa":3.2,
    "courses":["Algo","DB"],

}

for key,val in students.items():
    print(key,val)

print(f"name is: {students['name']}   courses are {students['courses']}")



msg="Hello this is string"

print(msg.strip())
print(msg.lower())
print(msg.replace("Hello","Hi"))

name="Hamza"
course="AI"

print(f"welcome to {course} taught by {name}")


#--------------lists--------------------

list=[10,4,3,2,6]

print(list[::-1])


print(list[0:len(list)])

print(list[2:4])

print(list[::2]) # print every 2nd character

print(list[:])

print(list[:3]) #1st 3 elements
print(list[-3:]) # last 3 elements

#lst[:]        → copy list
#lst[::-1]     → reverse list
#lst[:3]       → first 3 elements
#lst[-3:]      → last 3 elements
#lst[::2]      → every second element
#lst[1:-1]     → remove first and last element


#------------------------strings-------------------
text="PYTHON"

print(text[::-1])
print(text[:])

print(text[:2:-1])


line="Ali,23P-0556,CS"
print(line)
new=line.split(",") # list seprated by comma
print(new)
part=" | ".join(new)
print(part)

line2="Hamza,SE,21P-5213"
print(line2)
new=line2.split(",")
print(new)
part=" | ".join(new)
print(part)

#-----------------------LOOPS------------------
for i in range(5):
    print(f"HELLO world count: {i}")

for j in range(0,10,2):
    print(f"count: {j}")


count=0
while count<5:
    print(count)
    count+=1




#-------------------------lists tuples sets dicts--------------------
marks=[10,41,23,31]
print(marks[:])
marks.append(11) # add at the end
print(marks[:])


marks.insert(1,29)
print(marks[:])
marks.sort()

marks.sort(reverse=True)# descending order
print(marks[:])
print(marks[2:5])

student = {
"name": "Ali Khan",
"roll": "21P-0042",
"gpa": 3.6,
"courses": ["AI", "DB"]
}

student['sem']=6
keys=["name","gpa"]
for key,value in student.items():
    if(key in keys):
        print(key,value)

print(f"{student['name']} , {student['roll']} , {student['courses']} , {student['sem']}")


skills={"Python","C++","Python"}
print(skills)


#--------------------lambda funcition
square=lambda X:X**2
print(square(5))

add= lambda x,y:x+y
print(add(5,1))


#----------------loops comprehension

sqaures=[]
for i in range(5):
    sqaures.append(i**2)

print(sqaures)

sqaure=[i**2 for i in range(5) if i%2==0]
print(sqaure)


#------------------------------------Sorted using lambda----------------
sorted_students=sorted(students,key=lambda x:x['cgpa'],reverse=True)

for student in sorted_students:
    print(f"Name is: {student['name']} cgpa is: {student['cgpa']}")


highest=max(students,key=lambda x:x['cgpa'])
lowest=min(students,key=lambda x:x['cgpa'])

print(f"{highest['name']}")
print(f"{lowest['name']}")



#-----------------------Numpy-----------------------
import numpy as np

a = np.array([[1,2,3],[4,5,6],[7,8,9]])
b = np.array([[9,8,7],[6,5,4],[3,2,1]])

print(a @ b)              # matrix multiplication
print("------------")

print(a + b)              # element-wise addition
print("------------")

#print(np.linalg.inv(b))   # inverse of matrix
print("------------")

print(np.linalg.det(b))   # determinant


data=np.array([10,32,42,12,56])
y = np.array([15,25,35,45,55])

print(np.percentile(y,25))
mean=np.mean(data)
std=np.std(data)
corr=np.corrcoef(data,y)   #hours studied , marks  height vs weight
print(corr)

cov=np.cov(data,y)
print(f"covariance is: {cov}")


import numpy as np

rand=np.random.rand(3,2)
print(rand)


zeros=np.zeros((2,3))
print(zeros)

eye=np.eye(3)
print(eye)

arr=np.array([31,30,4,56])
print(np.sort(arr)[::-1])

spec=arr[arr>30]
print(spec)


#---------------Readoing and writing to a file-------------
with open("st.txt","w") as f:
    f.write("Name,Roll,GPA\n")
    f.write("Ali,23P0556,3.2\n")
    f.write("Hamza,23P0557,3.4\n")


with open("st.txt","r") as f:
    header = f.readline()

    for line in f:
        part = line.strip().split(",")
        print(f"Name: {part[0]}")

with open("st.txt","r") as f:
    content=f.readlines()
    part=" | ".join(content)
    print(part)


import csv
with open("data.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["name"], row["gpa"])


import csv

with open() as f:
    w=csv.writer(f)
    w.writerow([])

with open as f:
    l=csv.reader(f)
    for r in l:
        print(l)

roll=0
with open as f:
    l=csv.reader(f):
    for r in l:
        if r[1]==roll:
            print(r)








# slicing 

NumPy slicing is **very important in AI/ML labs** because it lets you **select parts of arrays (rows, columns, submatrices)** easily. Think of it like **cutting pieces from a matrix**.

I’ll explain it **step-by-step with simple examples**.

---

# 1️⃣ Creating a NumPy Array

First we create a matrix.

```python
import numpy as np

arr = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])

print(arr)
```

Output:

```
[[10 20 30]
 [40 50 60]
 [70 80 90]]
```

Think of it like:

| Row\Col | 0  | 1  | 2  |
| ------- | -- | -- | -- |
| 0       | 10 | 20 | 30 |
| 1       | 40 | 50 | 60 |
| 2       | 70 | 80 | 90 |

---

# 2️⃣ Basic Slicing Syntax

General format:

```
array[row_start:row_end , column_start:column_end]
```

Important rule:

```
start : end   → end NOT included
```

Example:

```python
arr[0:2 , 0:2]
```

Output:

```
[[10 20]
 [40 50]]
```

Explanation:

* Rows → `0,1`
* Columns → `0,1`

---

# 3️⃣ Access Single Element

```python
print(arr[1,2])
```

Output:

```
60
```

Because:

```
Row 1 → [40 50 60]
Column 2 → 60
```

---

# 4️⃣ Selecting a Full Row

```python
print(arr[1])
```

Output:

```
[40 50 60]
```

Another way:

```python
print(arr[1,:])
```

Meaning:

```
Row 1
All columns
```

---

# 5️⃣ Selecting a Full Column

```python
print(arr[:,1])
```

Output:

```
[20 50 80]
```

Meaning:

```
All rows
Column 1
```

---

# 6️⃣ Selecting Submatrix

Example:

```python
print(arr[0:2 , 1:3])
```

Output:

```
[[20 30]
 [50 60]]
```

Explanation:

Rows:

```
0,1
```

Columns:

```
1,2
```

---

# 7️⃣ Skipping Elements (Step Slicing)

Syntax:

```
start:end:step
```

Example:

```python
arr[:, ::2]
```

Output:

```
[[10 30]
 [40 60]
 [70 90]]
```

Explanation:

```
::2 → take every 2nd column
```

---

# 8️⃣ Reverse Array

```python
print(arr[::-1])
```

Output:

```
[[70 80 90]
 [40 50 60]
 [10 20 30]]
```

Rows reversed.

Full reverse:

```python
print(arr[::-1 , ::-1])
```

Output:

```
[[90 80 70]
 [60 50 40]
 [30 20 10]]
```

---

# 9️⃣ Modify Values Using Slicing

Slicing can **change values directly**.

Example:

```python
arr[0:2 , 0:2] = 0
print(arr)
```

Output:

```
[[ 0  0 30]
 [ 0  0 60]
 [70 80 90]]
```

---

# 🔟 1D Array Slicing

Example:

```python
a = np.array([10,20,30,40,50])
```

Examples:

```
a[1:4]   → [20 30 40]
a[:3]    → [10 20 30]
a[::2]   → [10 30 50]
a[::-1]  → [50 40 30 20 10]
```

---

# 1️⃣1️⃣ Boolean Slicing (Very Useful in AI)

Example:

```python
a = np.array([10,25,30,45,50])

print(a[a>30])
```

Output:

```
[45 50]
```

Meaning:

```
select elements greater than 30
```

---

# 1️⃣2️⃣ Fancy Indexing

Example:

```python
a = np.array([10,20,30,40,50])

print(a[[0,2,4]])
```

Output:

```
[10 30 50]
```

Select **specific indexes**.

---

# 🎯 Most Important Slicing Patterns for Exams

Remember these:

```python
arr[1]        # row
arr[:,1]      # column
arr[0:2,0:2]  # submatrix
arr[::-1]     # reverse
arr[:,::2]    # skip columns
a[a>30]       # condition filtering
