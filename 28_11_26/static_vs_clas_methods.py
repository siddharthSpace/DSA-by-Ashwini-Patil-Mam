class Student:
    school = "National High"

    @classmethod
    def change_school(cls , new_name): #modifies class-level data
        cls.school = new_name

    @staticmethod
    def is_pass(marks): #pure helper function(no self or cls)
        return marks >= 40

Student.change_school("global Academy")
print(Student.is_pass(75)) # output : true 