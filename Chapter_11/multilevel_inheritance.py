class employee:
    a=1
class programmer(employee):
    b=2
class manager(programmer):
    c=3

v=employee()
print(v.a)
v=programmer()
print(v.a,v.b)
v=manager()
print(v.a,v.b,v.c)