# Create a class with a class attribute a; create an object from it and set ‘a’ 
# directly using ‘object.a = 0’. Does this change the class attribute?  
'''
class new():
    a=1  #class attribute
objects=new()
objects.a=0  #instance attribute
print(objects.a)
'''

# Add a static method in problem 2, to greet the user with hello.
class new():
    a=1  #class attribute
    @staticmethod  #does not share all data with this function
    def greet():
        print("Good Day")
objects=new()
objects.a=0  #instance attribute
objects.greet()
print(objects.a)