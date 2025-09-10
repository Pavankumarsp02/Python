class University:
    colleges=50
    Name="VTU"
    print("Hello1")
    @staticmethod
    def e_date():
        return "12/04/2026"

class Colleges(University):
    branches=5
    print("Hello2")
    def internal_marks(self):
        print("12/02/2026")

class Branches(Colleges):
    sections=2
    print("Hello3")

student=Branches()
print(f"Total colleges are {student.colleges} and branches are {student.branches} and sections are {student.sections}")
print(student.Name)
print(student.e_date())
print(student.internal_marks())