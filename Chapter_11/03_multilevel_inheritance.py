class programmer:
    a=1
class coder(programmer):
    b=2
class tester(coder):
    c=3
o=programmer()
print(o.a)

o=coder()
print(o.a, o.b)

o=tester()
print(o.a, o.b, o.c)