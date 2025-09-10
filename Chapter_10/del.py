class dog:
    species="Canine"
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def bark(self):
        return (f"{self.name} is barking, its age is {self.age}")
dog1=dog("Buddy", 5)
print(f" {dog1.name}\n {dog1.age}\n {dog1.species}")
print(dog1.bark())

