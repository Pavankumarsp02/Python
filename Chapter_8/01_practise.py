# Write a program using functions to find greatest of three numbers
'''
def grea(n1,n2,n3):
    if(n1>n2 and n1>n3):
        return n1
    elif(n2>n1 and n2>n3):
        return n2
    else:
        return n3

num1=int(input("Enter 1st number: "))
num2=int(input("Enter 2nd number: "))
num3=int(input("Enter 3rd number: "))
    
a=grea(num1,num2,num3)
print(a)
'''


# Write a python program using function to convert Celsius to Fahrenheit
def fahr(c):
    return (c*1.8)+32

temp=int(input("Enter temperature in Celsius: "))
fa=fahr(temp)
print(fa)

# How do you prevent a python print() function to print a new line at the end. 
print ("This is the end of program ",end="")
print("Thankyou")
#use ,end="" to avoid new line