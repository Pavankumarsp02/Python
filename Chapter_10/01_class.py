class employee():
    language='Py'  #these are class attributes
    Salary=40000
    Desig='Manager'
harry=employee()
harry.Salary=55000  #this is instance attribute
#instance attributes have higher priority than the class attributes
print(harry.language, harry.Salary, harry.Desig)
Rohan=employee()
print(Rohan.Salary, Rohan.Desig)
