'''
import pyttsx3

engine = pyttsx3.init()
# List available voices
voices = engine.getProperty('voices')
# Change voice (pick index from printed list)
engine.setProperty('voice', voices[1].id)

def voice(num):
    engine.say(num)
    engine.runAndWait()

num=int(input("Enter a number: "))
num1=str(num)
voice(num1)
'''

if(False):
    print("Hello")
else:
    print("World")