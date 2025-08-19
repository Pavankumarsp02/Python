#fstring
a=input("Enter name")
print("Hello",a, ",Good Afternoon")
print(f"Hello {a}, Good Afternoon") #F-string, to add variables inbetween

#Replace name and date in below format
letter = ''' 
Dear <|Name|>,
You are selected!
<|Date|>'''
b=letter.replace("<|Name|>",a).replace("<|Date|>","5/8/2025") #chaining of string function
print(b)

#To detect double spacing in string
d="Hello this  is  assignment  3(double space inbetween)"
print(d.find("  ")) #gives the index at which double space is present

#To replace double space with single space
print(d) #original one
print(d.replace("  "," ").replace("double space inbetween","double space removed"))
print(d) #even after string operations, the original is same(string is immutable)

#Write a program to format the following letter using escape sequence characters
letter2 = "Dear Harry, this python course is nice. Thanks!" 
print("Dear Harry,\n This python course is nice.\nThanks!")