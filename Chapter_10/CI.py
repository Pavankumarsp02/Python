inv=int(input("Enter amount: "))
cyc=input("Interest cycle: M for Monthly, Y for yearly: ")
inte=float(input("Enter percentage of interest annually: "))
peri=int(input("Enter period in months: "))
peri1=peri/12
inte1=inte*0.01
if(cyc=="M" or cyc==1):
    cyc1=12
else:
    cyc1=1
Total=inv*((1+inte1/cyc1)**(cyc1*peri1))
print(f"Total: {round(Total,2)}")
