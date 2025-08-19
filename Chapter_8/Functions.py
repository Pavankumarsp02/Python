#functions
na=input("Enter username: ")

def wish(name):     #function definition, function with arguments
    print(f"Hello {name}")

wish(na)     #function call

#function with return value
def greet(name):
    print(f"Good Morning {name}")
    return "done"
a=greet(na)
print(a)