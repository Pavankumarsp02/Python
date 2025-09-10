# Write a class “Calculator” capable of finding square, cube and square root of a number.
import math
class Calculator:
    def __init__(self, nmb1):
        self.nmb1=nmb1
    def sqr(self):
        print(f"Result is {self.nmb1*self.nmb1}")
    def cub(self):
        print(f"Result is {self.nmb1**3}")
    def sqrt1(self):
        print(f"Result is {math.sqrt(self.nmb1)}")
nu1=int(input("Enter a number "))
nmb1=Calculator(nu1)
nmb1.sqr()
nmb1.cub()
nmb1.sqrt1()

 