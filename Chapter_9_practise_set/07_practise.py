# Write a program to find out the line number where python is present from ques 6. 
lineno=1
with open("log.txt") as f:
    content=f.readlines()
for line in content:
    if("python" in line):
        print(f"python is found in line: {lineno}")
        break
    lineno+=1
else:
    print("python not found")