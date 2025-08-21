# Write a program to read the text from a given file ‘poems.txt’ and find out 
# whether it contains the word ‘twinkle’. 
with open("poem.txt") as f:
    content=f.read()
if ("Twinkle" in content):
    print("Twinkle is present")
else:
    print("Twinkle is not present")
