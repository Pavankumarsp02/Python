# The game() function in a program lets a user play a game and returns the score 
# as an integer. You need to read a file ‘Hi-score.txt’ which is either blank or 
# contains the previous Hi-score. You need to write a program to update the Hi
# score whenever the game() function breaks the Hi-score. 
import random
def game():
    hiscore=random.randint(1,100)
    print(f"Current score is {hiscore}")
    with open("Hi_score.txt") as f:
        oldscore=f.read()
    if(oldscore=="" or int(oldscore)<=hiscore):
        with open("Hi_score.txt","w") as f:
            f.write(str(hiscore))
    f.close()
game()

        
