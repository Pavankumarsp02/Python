#Conditional Statements (if, elif and else)
#indentation(Spacing) plays role
a=int(input("Enter your age: "))

if(a>18):
    print("You are eligible for Driving license")
elif(a>=17 & a<=18):
    print("You are eligible for Learners License")
else:
    print("You are not eligible")