class employer: #parent class 1
    company="ITC Infotech"
    def deta(self):
        print(f"This employer is working in {self.company}")

class programmer: #parent class 2
    language="Python"
    def lang(self):
        print(f"The employer programming language is {self.language}")

class tester(employer,programmer): #derived child class
    def res(self):
        print("The program written by programmer is tested")

a=employer()
b=programmer()
c=tester()
# c.language="Java" #overriding class attributes
# print(b.language)
c.deta()
c.lang()
c.res()