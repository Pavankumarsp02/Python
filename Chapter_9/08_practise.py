# Write a program to make a copy of a text file “this. txt” 
'''
with open("this.txt") as f:
    content=f.read()
with open("this_copied.txt", "w") as f:
    f.write(content)
f.close()
'''

# Write a program to find out whether a file is identical & matches the content of 
# another file. 
'''
with open("this.txt") as f:
    content1=f.read()
with open("this_copied.txt") as f:
    content2=f.read()
if(content1==content2):
    print("Contents of file are identical")
else:
    print("Contents of file are not identical")
'''

#  Write a program to wipe out the content of a file using python. 
'''
with open("this_copied.txt","w") as f:
    f.write("")
'''