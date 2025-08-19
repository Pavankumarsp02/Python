# Write a program to find the sum of first n natural numbers using while loop.
'''n=int(input("Enter a number"))
i=1
sum=0
while (i<(n+1)):
    sum=sum+i
    i+=1
print (sum)'''

# Write a program to calculate the factorial of a given number using for loop.
'''n=int(input("Enter a number"))
fact=1
i=n
for c in range (n):
    if (i==0):
        break
    fact=fact*i
    i-=1
print(f"Factorial is {fact}") '''
     
#Write a program to print the following star pattern. 
#   * 
#  *** 
# ***** for n = 3
n=int(input("Enter a number"))
for i in range (1,n+1):
    print(" "*(n-i),end="")
    print("*"*(2*i-1),end="")
    print("")

'''* 
   ** 
   ***      for n = 3 '''
print("This is output of next question: ")
for i in range(1,n+1):
    print("*"*i)


'''
* * * 
*   *   for n = 3 
* * * 
''' 
print("This is output of next question")
for i in range(1,n+1):
    if(i==1 or i==n):
        print("*"*n)
    else:
        print(f"*{" "*(n-2)}*")