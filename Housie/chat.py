import random
import pyttsx3

def voice(num):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    num1=str(num)
    engine.say(num1)
    engine.runAndWait()
    

# Generate all numbers from 1 to 90 in random order
numbers = list(range(1, 91))
random.shuffle(numbers)
se1=[]
lh=[]


for num in numbers:
    in1=input()
    if(in1=='q'):
        print(sorted(se1))
    elif(in1=='e'):
        break
    elif(in1=='c'):
        print(sorted(se1))
        voice("To Verify enter 1 for line Housie and 2 for Full Housie")
        in2=int(input("To Verify enter 1 for line Housie and 2 for Full Housie: "))
        if(in2==1):
            it=6
        elif(in2==2):
            it=16
        else:
            it=6
            voice("Please Re enter your selection")
        i=1
        while(i<it):
            in3=int(input("Enter a number: "))
            lh.append(in3)
            i+=1
        print(f"This is lh list {lh}")
        all_present = all(x in se1 for x in lh)
        lh=[]
        if(all_present):
            voice("Line Housie successfull")
        else:
            voice("Please Verify once again")
    else:
        print(num)
        se1.append(num)
        voice(num)

voice("Game Completed")