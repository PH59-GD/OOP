import mysql.connector
import time
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="College_Management_System_Database"
)
cursor = db.cursor()

cursor.execute( """
        CREATE TABLE IF NOT EXISTS Student (
        StudentID INT PRIMARY KEY,
        Name VARCHAR(50),
        Major VARCHAR(50),
        Courses VARCHAR(50),
        GPA VARCHAR(50)
        )
""")

cursor.execute( """
        CREATE TABLE IF NOT EXISTS Faculty (
        FacultyID INT PRIMARY KEY,
        Name VARCHAR(50),
        Department VARCHAR(50),
        Teaches_Courses VARCHAR(50)
        
        )
""")
class Student_Master:
    def __init__(self):
        self.StuID = ""
        self.StuName = ""
        self.StuMajor = ""
        self.StuCourses = []
        self.StuGpa = ""
        self.SaveCourses = ""
    def Create_Student(self):
        self.StuID = int(input("Enter Student ID: "))
        self.StuName = input("Enter Student Name: ")
        self.StuMajor = input("Enter Student's Major: ")
        AC = int(input("How many courses to add to student?: "))
        for i in range(AC):
            self.StuCourses.append(input("Enter Course Name: "))
        for b in range(len(self.Courses)):
            self.SaveCourses += self.Courses[b] +","
        self.StuGpa = input("Enter Student's GPA: ")
        sql = "INSERT INTO Student VALUES (%s, %s, %s, %s, %s)"
        values = (self.StuID, self.StuName, self.StuMajor, self.StuCourses, self.StuGpa)
        cursor.execute(sql, values)
        db.commit()
    #def Display_Student(self, ):

    #def Modify_Student(self):

class Faculty_Master:
    def __init__(self):
        self.FacID = ""
        self.FacName = ""
        self.FacDepartment = ""
        self.FacTeachesCourses = ""
    #def Create_Faculty(self):

    #def Display_Faculty(self):

    #def Modify_Student(self):





while True:
    print("")
    print("[1] Student")
    print("[2] Faculty")
    print("[3] Exit")
    print("")
    UC = input("Input: ")
    if(UC == "1"):
        while True:
            print("")
            print("[1] Create Student")
            print("[2] Display Student")
            print("[3] Modify Student")
            print("[4] Back")
            print("")
            UC1 = input("Input: ")
            if(UC1 == "1"):
                NewStu = Student_Master()
                NewStu.Create_Student()
    elif(UC == "2"):
        while True:
            print("")
            print("[1] Create Faculty")
            print("[2] Display Faculty")
            print("[3] Modify Faculty")
            print("[4] Back")
            print("")
            UC2 = input("Input: ")
    elif(UC == "3"):
        break