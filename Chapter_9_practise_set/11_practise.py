# Write a python program to rename a file to “renamed_by_ python.txt. 
'''
with open("old.txt") as f:
    content=f.read()
with open("Python_renamed.txt","w") as f:
    f.write(content)
'''

#other way of solving it is by using os module, first copy contents of file and
# write in new renamed file and delete the old file
import os
with open("old.txt") as f:
    content=f.read()
with open("Python_renamed.txt","w") as f:
    f.write(content)
os.remove("old.txt")