# Q8. File Handling — Employee System: (5 Marks)
# • Create 'employees.txt' and write 5 employees with salary
# • Read and print the file
# • Append 2 more employees
# • Read and print updated file
# • Check if file exists using os.path.exists()
# • Delete the file
import os

file = open("employees.txt", "w")
file.write("Rahul - 30000\n")
file.write("Priya - 35000\n")
file.write("Rohan - 28000\n")
file.write("Sneha - 40000\n")
file.write("Aman - 32000\n")
file.close()

print("Initial File Data:")
file = open("employees.txt", "r")
print(file.read())
file.close()
file = open("employees.txt", "a")
file.write("Neha - 38000\n")
file.write("Karan - 45000\n")
file.close()
print("Updated File Data:")

file = open("employees.txt", "r")
print(file.read())
file.close()
if os.path.exists("employees.txt"):
    print("File exists")

os.remove("employees.txt")
print("File deleted")