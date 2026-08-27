class SchoolMember:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")


class Teacher(SchoolMember):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def display(self):
        super().display()
        print(f"Role: Teacher, Subject: {self.subject}")


class Student(SchoolMember):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def display(self):
        super().display()
        print(f"Role: Student, Grade: {self.grade}")


class Shape:
    def area(self):
        raise NotImplementedError("Subclasses should implement this method")


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def display(self):
        print(f"Rectangle width={self.width}, height={self.height}, area={self.area()}")


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

    def display(self):
        print(f"Triangle base={self.base}, height={self.height}, area={self.area()}")



teacher = Teacher("Alice", 40, "Mathematics")
student = Student("Bob", 16, "10th Grade")

teacher.display()
print()
student.display()
print()

rectangle = Rectangle(5, 3)
triangle = Triangle(4, 6)

rectangle.display()
triangle.display()
