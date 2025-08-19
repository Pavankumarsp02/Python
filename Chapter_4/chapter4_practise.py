#1
# Write a program to store seven fruits in a list entered by the user.

'''fruits=[]

f1=input("Enter fruit ")
fruits.append(f1)
f2=input("Enter fruit ")
fruits.append(f2)
f3=input("Enter fruit ")
fruits.append(f3)
f4=input("Enter fruit ")
fruits.append(f4)
f5=input("Enter fruit ")
fruits.append(f5)
f6=input("Enter fruit ")
fruits.append(f6)
f7=input("Enter fruit ")
fruits.append(f7)

print(fruits)'''

#2 Write a program to accept marks of 6 students and display them in a sorted manner.
'''
Marks=[]
st1=int(input("Enter marks of student 1: "))
Marks.append(st1)
st2=int(input("Enter marks of student 1: "))
Marks.append(st2)
st3=int(input("Enter marks of student 1: "))
Marks.append(st3)
st4=int(input("Enter marks of student 1: "))
Marks.append(st4)
st5=int(input("Enter marks of student 1: "))
Marks.append(st5)
st6=int(input("Enter marks of student 1: "))
Marks.append(st6)

Marks.sort()
print(Marks)
'''


#3 Check that a tuple type cannot be changed in python.
tup1=("Apple","Banana")
# tup1.append("Orange")
# tup1[2]="Orange"

#4 Write a program to sum a list with 4 numbers.
numbe=[2,3,4,5]
print(numbe[0]+numbe[1]+numbe[2]+numbe[3])
#or you can use builtin function sum
print(sum(numbe))

#5 Write a program to count the number of zeros in the following tuple: 
as5 = (7, 0, 8, 0, 0, 9)
print(as5.count(0))