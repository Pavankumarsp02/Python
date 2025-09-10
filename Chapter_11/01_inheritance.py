class employer: #parent class
    company="ITC"
    def deta(self):
        print(f"This employer is working in {self.company}")

class programmer(employer): #derived child class
    language="Python"
    def lang(self):
        print(f"The employer programming language is {self.language}")
a=employer()
b=programmer()
b.deta() #you can also access methods (functions) of parent class
b.lang() #accessing methods of its own class
