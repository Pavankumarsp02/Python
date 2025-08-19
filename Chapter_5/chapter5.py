#Dictionary and Sets
Dict1={"Ramesh": 49, "Raju": 69, "Rakesh":35}

print(Dict1)
print(Dict1.get("Ramesh"))
print(Dict1["Ramesh"])  #the output of this is same like above, 
#but if the key is not mentioned in dict1, then it returns error.
print(Dict1.get("Praveen")) #Key "Praveen" is not mentioned in dict1.
#If that key is not present then dictionary returns "None", it does not sends error like list.
Dict1.pop("Raju") #Raju and its value is removed from Dict1
print(Dict1)
Dict1.clear() #Clears entire Dictionary Keys and Value
print(Dict1)

#Sets
#Similar to Dictionary, but there are no keys.
Se1={23,45,67,69,45}
print(type(Se1))
print(Se1) #The printed values are not in order.
#Repeated values are not printed (ex:45)
Se1.add(35) #Sets are mutable (new values can be added)
print(Se1)

#To create empty set, As both Dictionary and Set are enclosed in {}.
Se2={}  #this creates empty dictionary
print(type(Se2))
Se3=set() #this creates empty set
print(type(Se3))

#Set Operations
Se3.add(44)
Se3.add(55)
Se3.add(66)
print(Se3)
Se3.discard(44)
print(Se3)
Se3.pop()  #pops any random value from the set.
print(Se3)

#Union and Intersection
Se4={1,2,3,4,5}
Se5={4,5,6,7,8}
print(Se4.union(Se5))  #union=All elements from both Se4 and Se5 without repeating
print(Se4.intersection(Se5))  #prints only repeated values



