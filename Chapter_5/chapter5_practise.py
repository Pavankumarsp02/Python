#1: Program to create a dictionary of Hindi words with values as their English translation. Provide user with an option to look it up! 
'''Dict1={"Bholo":["Tell", "Say"], "Socho":"Think", "Baito":["Sit", "Be Seated"]}
inp=input("Enter Hindi word: ")
ou=Dict1.get(inp)
if ou==None: print("!Word not found")
else: print(Dict1.get(inp))'''

#or
'''print(Dict1[inp])'''

#2:  Program to input eight numbers from the user and display all the unique numbers (once)
'''Se1=set()
inp1=int(input("Enter 1st number"))
Se1.add(inp1)
inp2=int(input("Enter 2st number"))
Se1.add(inp2)
inp3=int(input("Enter 3rd number"))
Se1.add(inp3)
inp4=int(input("Enter 4th number"))
Se1.add(inp4)
inp5=int(input("Enter 5th number"))
Se1.add(inp5)
inp6=int(input("Enter 6th number"))
Se1.add(inp6)
inp7=int(input("Enter 7th number"))
Se1.add(inp7)
inp8=int(input("Enter 8th number"))
Se1.add(inp8)
print(Se1)'''


#3: Can we have a set with 18 (int) and '18' (str) as a value in it? 
'''Se2=set()
Se2.add(18)
Se2.add("18")
print(Se2)'''

#4:  What will be the length of following set s: # length of s after these operations?
s= set()  
s.add(20)   #integer
s.add(20.0)  #float
s.add('20')  #string
print(s)     #only int and str is printed, bcz float is converted to int
print(len(s))  #bcz 20.0 (.0) numeric value is equal to integer format

#5:  s = {}  What is the type of 's'? 
'''s={}
print(type(s))
Dictionary'''

#6: Create an empty dictionary. Allow 4 friends to enter their favorite language as 
#value and use key as their names. Assume that the names are unique. 
d={}
name=input("Enter Friend name")
lang=input("Enter fav language")
d.update({name:lang})
name=input("Enter Friend name")
lang=input("Enter fav language")
d.update({name:lang})
name=input("Enter Friend name")
lang=input("Enter fav language")
d.update({name:lang})
name=input("Enter Friend name")
lang=input("Enter fav language")
d.update({name:lang})
print(d)

#7: If the names of 2 friends are same; what will happen to the program in problem 6? 
'''The last updated data is stored'''

#8: If languages of two friends are same; what will happen to the program in problem 6?
'''The values are repeated, no problem in similar values''' 

#9: Can you change the values inside a list which is contained in set S? 
'''s = {8, 7, 12, "Harry", [1,2]}'''
'''You cannot include list inside the Set, bcz set should be immutable and hashable but lists are mutable and hashable''' 