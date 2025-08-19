import random
in1=int(input("Enter your Choice (-1 for Water, 0 for Gun and 1 for Snake): "))
Dict1={1:"Snake", 0:"Gun", -1:"Water"}
Computer=random.choice([-1, 0, 1])
print(f"Computer choosen {Dict1[Computer]}")
print(f"Your choice {Dict1[in1]}")

'''
if(in1==Computer):
    print("Draw")
elif(Computer==1 and in1==-1):
    print("You lose")
elif(Computer==1 and in1==0):
    print("You Win")    
elif(Computer==-1 and in1==1):
    print("You Win")
elif(Computer==-1 and in1==0):
    print("You lose")
elif(Computer==0 and in1==1):
    print("You lose")
elif(Computer==0 and in1==-1):
    print("You Win")

'''
Res=Computer-in1
if (Res==1 or Res==-2):
    print("You Won")
elif(Res==2 or Res==-1):
    print("You Lose")
elif(Res==0):
    print("Draw")