#Lists and Tuples
#Lists are muttable
a=["Apple", 74, 22.34, "Rohan"] #a is a list

print(a)
a.append("Ramesh")
print(a.index("Ramesh"))
# a.clear()
# print(a)
print(a.count("Apple"))  #counts number of times the string/value is repeated in list
b=a.copy()
print(f"This is copied list b={b}")

#extend
c=["Banana","Cat","Dog"]  #new string
a.extend(c)  #Both lists gets concatinated and stored in 1st list
print(f"This is extended list {a}")
print(f"this is unaltered 2nd list {c}")  #Second string is unaltered

#insert
a.insert(2,"BMW")
print(f"Inserted BMW at index 2{a}")

#Pop
a.pop(0)
print(f"Pop's the 0th index element {a}")

#Remove
a.remove("Rohan")
print(f"Rohan is removed from list{a}")

#Reverse
a.reverse()
print(a)

#a.sort is not valid, as list contains str and float