# Q7. Set & Dictionary Operations: (6 Marks)
# • Create a set of 6 students (with 2 duplicates)
# • Print set — duplicates automatically removed
# • Add 2 new students to set
# • Create a dictionary of 4 students with their marks
# • Loop through dictionary:
# fi marks >= 75: print 'Distinction'
# fi marks >= 60: print 'Pass'
# fi marks < 60 : print 'Fail

Students= {"Nixs", "Pihu","Poonam", "John", "John", "Tristain"}
print(Students)
Students.add("Dante")
Students.add("Amara")
print(Students)

marks={
    "Nixs": 89,
    "Dante" :75,
    "Amara" : 87,
    "John" :75
}
for name, mark in  marks.items():
    if mark>=75:
        print("Distinction")

    elif mark>=60:
        print("Pass")

    else:
        print("Fail")