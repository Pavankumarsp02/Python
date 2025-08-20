# Write a program to read the text from a given file ‘poems.txt’ and find out 
# whether it contains the word ‘twinkle’. 
'''
f=open("poems.txt","r")
data=f.read()
print(data)
if ("twinkle" in data):
    print("Twinkle is found")
else:
    print("Twinkle is not found")
f.close()
'''

# The game() function in a program lets a user play a game and returns the score 
# as an integer. You need to read a file ‘Hi-score.txt’ which is either blank or 
# contains the previous Hi-score. You need to write a program to update the Hi
# score whenever the game() function breaks the Hi-score. 
def game():
    hsco=int(input("Enter your High score: "))
    return hsco
hsco=game()
f=open("Hi_score.txt")
data=f.read()
f.close()
print(int(data))
if (int(data)<=hsco or data==""):
    print("High score created")
    f=open("Hi_score.txt","w")
    str_hsco=str(hsco)
    f.write(str_hsco)
else:
    print("No new high score")
f.close()