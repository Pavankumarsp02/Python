f=open("text.txt")
data=f.read()
print(data)
f.close()
     
f=open("text.txt","w")
st="This is from a write program"
f.write(st)
f.close()
