# Q4. Create a Student Registration System: (5 Marks)
# • Create your own exception: InvalidAgeError
# • Create your own exception: InvalidMarksError
# • Ask user to enter: name, age, marks
# • If age < 15 or age > 30 fi raise InvalidAgeError
# • If marks < 0 or marks > 100 fi raise InvalidMarksError
# • If valid fi print 'Student registered successfully!

class InvalidAgeError(Exception):
    pass
class InvalidMarksError(Exception):
    pass

try:
    name=input("enter name:")
    age = int(input("enter age"))
    marks= float(input("enter marks"))
    if age <15 or age>30:
        print("invalid age")
    
    if marks < 0 or marks >100:
        print('invalide marks')
    print("student registred successfully")

except InvalidAgeError:
    print(InvalidAgeError)
except InvalidMarksError:
    print(InvalidMarksError)