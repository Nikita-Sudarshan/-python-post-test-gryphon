# Q9. JSON — Student Database: (5 Marks)
# • Create a list of 4 students:
# Each student: name, age, city, course, marks
# • Save to 'students.json' with indent=4
# • Read the file back
# • Print only students with marks > 70
# • Print total number of students

import json
students = [
    {"name": "Rahul", "age": 20, "city": "Nagpur", "course": "BTech", "marks": 85},
    {"name": "Priya", "age": 21, "city": "Pune", "course": "BCA", "marks": 72},
    {"name": "Rohan", "age": 19, "city": "Mumbai", "course": "BSc", "marks": 65},
    {"name": "Sneha", "age": 22, "city": "Delhi", "course": "BTech", "marks": 90}
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)
with open("students.json", "r") as file:
    data = json.load(file)


print("Students with marks greater than 70:")
for student in data:
    if student["marks"] > 70:
        print(student["name"], "-", student["marks"])


print("Total Students:", len(data))