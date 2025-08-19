#break, continue and pass statement
#break
'''for i in range(25):
    print(i)
    if i==7:
        break  #The control completely gets exited from the loop'''

#continue
'''for i in range(25):
    if i==7:
        continue  #only 7 gets skipped from the loop, (The further process of specific iteration gets skipped)
    print(i)'''

#pass
i=0
for i in range (25):
    pass  #it does nothing, but give a chance to work on later. without throwing error

while (i<5):
    print(i)
    i+=1