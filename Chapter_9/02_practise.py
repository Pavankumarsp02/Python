# A file contains a word “Donkey” multiple times. You need to write a program 
# which replace this word with ##### by updating the same file.  
st=input("Enter a word to be removed: ")
with open("02_practise_supporting.txt", "r+") as f:
    data=f.read()
    data1=data.replace(st, "#####")
    f.write(data1)

    