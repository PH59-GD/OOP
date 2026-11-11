import mysql.connector
import time
#241 242 business casual
# http://localhost/phpmyadmin5.2.3/index.php?route=/sql&pos=0&db=college_management_database&table=faculty
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="College_Management_Database"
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
        for b in range(len(self.StuCourses)):
            self.SaveCourses += self.StuCourses[b] +","
        self.StuGpa = input("Enter Student's GPA: ")
        sql = "INSERT INTO Student VALUES (%s, %s, %s, %s, %s)"
        values = (self.StuID, self.StuName, self.StuMajor, self.SaveCourses, self.StuGpa)
        cursor.execute(sql, values)
        db.commit()
    def Display_Student(self):
        cursor.execute("SELECT * FROM Student")
        for row in cursor.fetchall():
            print(row)


    def Modify_Student(self):
        self.StuID = int(input("Enter Student ID: "))
        self.StuName = input("Enter New Student Name: ")
        self.StuMajor = input("Enter New Student's Major: ")
        AC = int(input("How many courses to add to student?: "))
        for i in range(AC):
            self.StuCourses.append(input("Enter Course Name: "))
        for b in range(len(self.StuCourses)):
            self.SaveCourses += self.StuCourses[b] +","
        self.StuGpa = input("Enter Student's New GPA: ")
        sql = """
        UPDATE Student
        SET Name =%s, 
        Major =%s,
        Courses =%s,
        GPA =%s,
        WHERE StudentID =%s
        """
        cursor.execute(sql,(self.StuName, self.StuMajor, self.SaveCourses, self.StuGpa, self.StuID)) #ERROR NEAR HERE
        print("Record Updated!" if cursor.rowcount else "Student not found!")

class Faculty_Master:
    def __init__(self):
        self.FacID = ""
        self.FacName = ""
        self.FacDepartment = ""
        self.FacTeachesCourses = []
        self.SaveTaughtCourses = ""
    def Create_Faculty(self):
        self.FacID = int(input("Enter Faculty ID: "))
        self.FacName = input("Enter Faculty Name: ")
        self.FacDepartment = input("Enter Faculty's Department: ")
        AC = int(input("How many courses does this faculty teach?: "))
        for i in range(AC):
            self.FacTeachesCourses.append(input("Enter Course Name: "))
        for b in range(len(self.FacTeachesCourses)):
            self.SaveTaughtCourses += self.FacTeachesCourses[b] +","
        sql = "INSERT INTO Faculty VALUES (%s, %s, %s, %s)"
        values = (self.FacID, self.FacName, self.FacDepartment, self.SaveTaughtCourses)
        cursor.execute(sql, values)
        db.commit()
        
    def Display_Faculty(self):
        cursor.execute("SELECT * FROM Faculty")
        for row in cursor.fetchall():
            print(row)

    def Modify_Faculty(self):
        self.FacID = int(input("Enter Faculty ID: "))
        self.FacName = input("Enter New Faculty Name: ")
        self.FacDepartment = input("Enter New Faculty's Department: ")
        AC = int(input("How many courses does this faculty teach?: "))
        for i in range(AC):
            self.FacTeachesCourses.append(input("Enter Course Name: "))
        for b in range(len(self.FacTeachesCourses)):
            self.SaveTaughtCourses += self.FacTeachesCourses[b] + ","
        sql = """
                UPDATE Faculty
                SET Name =%s, 
                Department =%s,
                Teaches_Courses =%s,
                WHERE FacultyID =%s
                """
        cursor.execute(sql, (self.FacName, self.FacDepartment, self.SaveTaughtCourses, int(self.FacID))) #ERROR NEAR HERE
        print("Record Updated!" if cursor.rowcount else "Student not found!")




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
            elif(UC1 == "2"):
                DSPLYStu = Student_Master()
                DSPLYStu.Display_Student()
            elif(UC1 == "3"):
                ModStu = Student_Master()
                ModStu.Modify_Student()
            elif(UC1 == "4"):
                break
    elif(UC == "2"):
        while True:
            print("")
            print("[1] Create Faculty")
            print("[2] Display Faculty")
            print("[3] Modify Faculty")
            print("[4] Back")
            print("")
            UC2 = input("Input: ")
            if(UC2 == "1"):
                NewFac = Faculty_Master()
                NewFac.Create_Faculty()
            elif(UC2 == "2"):
                DSPLYFac = Faculty_Master()
                DSPLYFac.Display_Faculty()
            elif(UC2 == "3"):
                ModFac = Faculty_Master()
                ModFac.Modify_Faculty()
    elif(UC == "3"):
        break
        
        
        
        
        
        
        
        
        
