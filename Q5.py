# Q5. Create a File Reader System: (5 Marks)
# • Ask user to enter a filename
# • Try to open and read the file
# • If file not found fi print 'File does not exist!'
# • If file is empty fi print 'File is empty!'
# • If success fi print total number of lines in file
# • Add finally block fi print 'Operation complete!'

try:
    filename= input("enter file name")
    file = open(filename, "r")
    data = file.readlines()

    if len(data)==0:
        print("empty")
    else:
        print("total lines", len(data))

except FileExistsError:
    print("file exist")