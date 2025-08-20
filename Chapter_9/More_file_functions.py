f=open("text.txt")

# data=f.readlines()
# print(data, type(data))

'''
data1=f.readline()
print(data1)

data2=f.readline()
print(data2)

data3=f.readline()
print(data3)
'''
#This can also be implemented using while loop
line=f.readline()
while(line !=""):
    print(line)
    line=f.readline()
    
f.close()