na=input("Enter username: ")

def wish(name,ending="Thanks"):     #Thanks is only considered when 2nd argument is not provided in function call
    print(f"Hello {name}")
    print(ending)

wish(na,"Thankyou")  #Sending both 1st and 2nd arguments
wish(na)    #Sending only 1st argument