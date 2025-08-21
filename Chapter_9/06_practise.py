# Write a program to mine a log file and find out whether it contains ‘python’. 
'''
with open("log.txt", "r") as f:
    content=f.read()
if ("python" in content):
    print("Python is found")
else:
    print("Python not found")
'''
# Write a program to find out the line number where python is present from ques 6
with open("log.txt","r") as f:
    content=f.readlines()
lineno=1
for line in content:
    if("Python" in line):
        print(f"Python is present in line: {lineno}")
        break
    lineno+=1
