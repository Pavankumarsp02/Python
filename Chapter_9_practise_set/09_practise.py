# Write a program to find out whether a file is identical & matches the content of 
# another file. 
with open("this.txt") as f:
    content=f.read()
with open("this_copied.txt") as f:
    content2=f.read()
if(content==content2):
    print("Contents of files matched")
else:
    print("Contents of file not matched")