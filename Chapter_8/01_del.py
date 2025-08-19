# Write a program using functions to find greatest of three numbers. 
'''
def gret(n1,n2,n3):
    if(n1>n2 and n1>n3):
        return n1
    elif(n2>n1 and n2>n3):
        return n2
    else:
        return n3
n1=int(input("Enter a number: "))
n2=int(input("Enter a number: "))
n3=int(input("Enter a number: "))
print (f"The greatest number is: {gret(n1,n2,n3)}")
'''

# Write a python program using function to convert Celsius to Fahrenheit. 
'''
Celsius=int(input("Enter Temperature: "))
def fahr(Celsius):
    return (Celsius*1.8)+ 32
print(f"In Fahrenite: {round(fahr(Celsius), 2)}")   #round(value, digits_after_decimal_point)
'''

# How do you prevent a python print() function to print a new line at the end. 
'''
print("This is First line ",end="")
print("This is Second line")
'''

# Write a recursive function to calculate the sum of first n natural numbers. 
'''
n=int(input("Enter a number: "))
def sum1(n):
    if n==1:
        return 1
    return n+sum1(n-1)
print(f"Sum is {sum1(n)}")
'''
