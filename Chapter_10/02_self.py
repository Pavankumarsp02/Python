class employee():
    language='Py'  #these are class attributes
    Salary=40000
    Desig='Manager'
    def getInfo(self):
        print(f"Language is {self.language} and Salary is {self.Salary}")
    @staticmethod    #adding self can be avoided using this, which avoids sending of all data to function
    def greet():
        print("Good Day")
    def __init__(self):
        print("Hello this is init function")
   

Rohan=employee()
print(Rohan.Salary, Rohan.Desig)
Rohan.getInfo()
Rohan.greet() 
# employee.getInfo(Rohan) #same as above instruction
# One argument is sent, but getinfo function has 0 input arguments, So its necessary to add self