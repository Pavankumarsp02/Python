# Write a recursive function to calculate the sum of first n natural numbers.
'''
n=int(input("Enter a number: "))
def sum(n):
    if(n==1):
        return 1
    return n+sum(n-1)
su=sum(n)
print(su)
'''

# vWrite a python function to print first n lines of the following pattern: 
#  *** 
#  **               
#  *  for n=3
'''
n=int(input("Enter a number: "))
def star(n):
    for i in range (n,0,-1):
        print ("*"*i)
star(n)
'''

# Same program using Recurison
n=int(input("Enter a number: "))
def star(n):
    if (n==0):
        return
    print("*"*n)
    return star(n-1)
star(n)


# Write a python function which converts inches to cms. 
'''
inc=int(input("Enter length in inches: "))
def cm(inc):
    return inc*2.54
print(f"The length in cm is: {cm(inc)}")
'''