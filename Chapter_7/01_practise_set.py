# Write a program to print multiplication table of a given number using for loop. 
'''num=int(input("Enter a number"))
for i in range (1,11):
    print(f"{num} x {i} = {num*(i)}")'''


#Write a program to greet all the person names stored in a list ‘l’ and which starts with S. 
'''l = ["Harry", "Soham", "Sachin", "Rahul"]
for name in l:
    if(name.startswith("S")):
        print(f"Hello {name}")'''

#attempt problem 1 using while loop
'''num=int(input("Enter a number"))
i=1
while (i<11):
    print(f"{num} x {i} = {num*i}")
    i=i+1'''

# Write a program to find whether a given number is prime or not.
num1=int(input("Enter a number: "))
i=0
for i in range (2,num1):
    if (num1%i)==0:
      print("Number is not prime")
      break
else:
    print("Number is Prime")