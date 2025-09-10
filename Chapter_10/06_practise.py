# Can you change the self-parameter inside a class to something else (say 
# “harry”). Try changing self to “slf” or “harry” and see the effects. 
class employee():
    language='Py'  #these are class attributes
    Salary=40000
    Desig='Manager'
    def getInfo(harry):
        print(f"Language is {harry.language} and Salary is {harry.Salary}")
    @staticmethod    #adding self can be avoided using this, which avoids sending of all data to function
    def greet():
        print("Good Day")
    def __init__(self):
        print("Hello this is init function")
Rohan=employee()
print(Rohan.Salary, Rohan.Desig)
Rohan.getInfo()
Rohan.greet()