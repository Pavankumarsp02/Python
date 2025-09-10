# Create a class “Programmer” for storing information of few programmers working at Microsoft.
class Programmer:
    language="Python Developers"
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
p=Programmer("Harry", 120000)
print(p.name, p.salary, p.language)
