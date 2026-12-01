import datetime
import threading
import time
import grade

class InvalidMarksError(Exception):
    """Raised when marks are outside the valid range(0 - 100)"""
    pass

class Student:
    total_students = 0
    
    def __init__(self , roll_no , name):
        self.rollno = roll_no
        self.name = name
        self.marks = 0
        self.admission_date= datetime.date.today()
    Student.total_students += 1

    def get_marks(self):
        return self.__marks
    
    def set_marks(self, marks):
        if marks < 0 or marks > 100:
            raise
        InvalidMarksError("Marks Must be between 0 and 100")

        self.__marks = marks
    
    def get_grade(self):
        return

    grade.calculate_grade(self.__marks)


    @classmethod
    def get_total_students(cls):
        return cls.total_students
    
    def __gt__(self, other):
        return self.__marks > other.__marks
    
    def display_details(self):
        print(f"Roll No: {self.roll_no} | Name: {self.name}|" 
              f"Date: {self.admission_date}| Marks:{self.get_marks()}|"
              f"Grade:{self.get_grade()}")

    class Classroom:
        def __init__(self, class_name):
            self.class_name = class_name
            self.students = []

        def add_student(self, student):
            self.students.append(student)
        
        def show_all_students(self):
            print(f"\n==={self.class_name} Report (total : {Students.get_total_students()})===")

            for s in self.students:
                s.display_details()

        def generate_report(classroom):
            print(f"\nGenerating report for {classroom.class_name}...")
            time.sleep(2)

            classroom.show_al_students()
            print("Report generation completed")

        if _name_ == "_main_":
            