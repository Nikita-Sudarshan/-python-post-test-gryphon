# Q2. Create an Inheritance program using School System: (3 Marks)
# • Class Person fi walk(), talk()
# • Class Teacher(Person) fi teach()
# • Class Student(Person) fi study()
# Create objects of Teacher and Student, call all methods including inherited ones.

class Person:
    def walk(self):
        print("person is walking")
    def talk(self):
        print("person is talking")

class Teacher(Person):
    def teach(self):
        print("person is teaching")

class Student(Person):
    def study(self):
        print("student is studying")

t= Teacher()
t.walk()
t.talk()
t.teach()
print()
