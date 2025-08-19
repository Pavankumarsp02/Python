# Write a program to find the greatest of four numbers entered by the user.
a=[]
in1=int(input("Enter a number"))
a.append(in1)
in2=int(input("Enter a number"))
a.append(in2)
in3=int(input("Enter a number"))
a.append(in3)
in4=int(input("Enter a number"))
a.append(in4)
if (a[0]>a[1] and a[0]>a[2] and a[0]>a[3]):
    print("First number is greater")
elif (a[1]>a[0] and a[1]>a[2] and a[1]>a[3]):
    print("Second number is greater")
elif (a[2]>a[0] and a[2]>a[1] and a[2]>a[3]):
    print("Third number is greater")
elif (a[3]>a[0] and a[3]>a[1] and a[3]>a[2]):
    print("Fourth number is greater")
else:
    print("Any 2 numbers are same")
print(a[0])