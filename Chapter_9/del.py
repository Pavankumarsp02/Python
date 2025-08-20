# The game() function in a program lets a user play a game and returns the score 
# as an integer. You need to read a file ‘Hi-score.txt’ which is either blank or 
# contains the previous Hi-score. You need to write a program to update the Hi
# score whenever the game() function breaks the Hi-score. 
import random
def game():
    hiscore=random.randint(1, 77)
    print(f"Score is {hiscore}")
    with open("Hi_score.txt") as f:
        data=f.read()
        f.close()
        with open("Hi_score.txt","w") as f1:
            if(data=="" or int(data)<=hiscore):
                f1.write(str(hiscore))
                f1.close()
                print("High score created")
            else:
                print("No high score")

game()