# Write a python function to remove a given word from a list ad strip it at the same time.
'''
ad=["Hello","Good", "Raju", True, 74, 95]
print(ad)
wrd=input("Enter a word to be removed: ")
def re(adf,wrdf):
    adf.remove(wrdf)
    return adf
updt=re(ad,wrd)
print(updt)
'''

#With Strip
def rem(l,word):
    n=[]
    for item in l:
        if not(item==word):
            n.append(item.strip(word))
    return n
l=["Hello","Good", "Raju","an","Rehan"]
print(rem(l,"an"))

# Write a python function to print multiplication table of a given number.
'''
n=int(input("Enter a number: "))
def table(n):
    for i in range(1,11):
        print(f"{n}x{i}={n*i}")
table(n)
'''