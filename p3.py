class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def print(self):
        print(f"name is: {self.name}, age is {self.age}")


class Student(Person):
    def __init__(self, name, age, roll):
        super().__init__(name, age)
        self.roll = roll

    def print(self):
        super().print()  # Call Person.print()
        print(f"roll: {self.roll}")


class TA(Student):
    def __init__(self, name, age, roll, course):
        super().__init__(name, age, roll)
        self.course = course

    def print(self):
        super().print()  # Call Student.print()
        print(f"He is a TA of {self.course}")


# Create TA object
t = TA("Ali", 22, "23P-0556", "Algo")
t.print()

# Check isinstance
print(isinstance(t, Person))