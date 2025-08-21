# A file contains a word “Donkey” multiple times. You need to write a program 
# which replace this word with ##### by updating the same file. 
''' 
word=input("Enter a word to be replaced: ")
with open("02_practise_supporting.txt", "r") as f:
    content=f.read()
contentnew=content.replace(word, "######")
with open("02_practise_supporting.txt", "w") as f:
    f.write(contentnew) 
f.close()
'''

# Repeat program 4 for a list of such words to be censored.
'''
words=["Donkey", "Monkey", "Bad"]
with open("02_practise_supporting.txt", "r") as f:
    content=f.read()
for word in words:
    content=content.replace(word, "#"*len(word))
with open("02_practise_supporting.txt", "w") as f:
    f.write(content)
f.close()
'''