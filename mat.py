2. Strings & Manipulation (The "Superpowers")
Essential for the Word Frequency Analyzer (T2) and Chatbot (T3).


f-strings: f"Hello {name}" for easy formatting.


Slicing: text[start:stop:step].


text[::-1] reverses a string.


text[0:3] gets the first three characters.

Methods:


.strip(): Removes leading/trailing whitespace.
+1


.lower() / .upper() / .title(): Case conversion.
+1


.split(","): Converts string to a list.


", ".join(list): Converts list back to a string.


.replace("old", "new"): String replacement.


.count("word"): Counts occurrences.

3. Data Structures: Lists, Dicts, Tuples, Sets
Structure	Syntax	Key Property	Use Case
List	[1, 2, 3]	
Ordered, mutable 

Dynamic arrays/vectors
Dict	{"k": "v"}	
Key-Value pairs 
+1

Hash maps/JSON-like data
Tuple	(1, 2)	

Immutable (cannot change) 

Coordinates/Fixed data
Set	{1, 2}	
Unique elements only 

Removing duplicates
Crucial List/Dict Operations:


list.append(x): Add to end.


list.sort(): In-place sorting.


dict.get("key", default): Safe access; returns default if "key" is missing.


sorted(list_of_dicts, key=lambda x: x['gpa'], reverse=True): Sorting students by CGPA.

4. Control Flow & Loops
Loops:


for i in range(5): (0 to 4).


for i in range(start, stop, step):.


for item in list: (No index needed).


While: while condition: (Note: Python has no count++; use count += 1).
+1


List Comprehensions: [i**2 for i in range(10) if i % 2 == 0].
+1

5. Functions & OOP (Mapping C++ Knowledge)

Function Definition: def func(a, b=10): (Supports default arguments).
+1


Multiple Returns: return min, max, avg (Returns a tuple automatically).
+1


Lambda: square = lambda x: x ** 2.

OOP:


__init__(self, ...): The constructor (replaces C++ constructor).


self: Replaces this pointer; must be the first argument in methods.


super().__init__(): Calls the parent constructor.


@property: Creates a "getter".

6. NumPy: The AI Foundation
Required for the Matrix Calculator (T4) and Neural Network Math (P5).


Basics: import numpy as np.


Creation: np.zeros((3,3)), np.ones((2,4)), np.eye(3) (Identity).


Math: * A @ B: Matrix multiplication (Not element-wise!).
+1


A.T: Transpose.


np.linalg.inv(A): Inverse.


np.mean(data), np.std(data): Statistics.

Activation Functions:


Sigmoid: 1 / (1 + np.exp(-x)).
+1


ReLU: np.maximum(0, x).
+1

7. File I/O & Error Handling

The with statement: Always use with open("file.txt", "r") as f: (auto-closes file, like RAII in C++).


Modes: "r" (read), "w" (write/overwrite), "a" (append).
+1


CSV: import csv then csv.DictReader(f) to treat rows as dictionaries.


Exceptions: try...except ValueError...finally.

8. Exam Strategy Tips (Based on Tasks)

Alignment: In the Transcript Generator (T1), use f-string padding: f"{name:<20} {gpa:>5}".


Probability: For the Cricket Simulator (T3), use random.choices(outcomes, weights=[30, 25, ...]).


Unique Items: For the Food Randomizer (P4), use random.sample(list, k) to avoid repeats.

Operator Overloading: For the Mini NumPy (T4), remember:

__add__ for +

__matmul__ for @


