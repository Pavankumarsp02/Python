# Repeat program 4 for a list of such words to be censored. 
words=["Donkey", "Monkey", "Bad"]
with open("text.txt") as f:
    content=f.read()
for word in words:
    if (word in content):
        content=content.replace(word, "#"*len(word))
        with open("text.txt", "w") as f:
            f.write(content)
