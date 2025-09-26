class employee:
    def __init__(self):
        print("The constructor for employee")
    a=1
class programmer(employee):
    def __init__(self):
     print("The constructor for programmer")
    b=2
class manager(programmer):
  
    def __init__(self):
     super().__init__()
     print("The constructor for manager")  # aa child ma parent nu constructor pan call thai chhe 
    c=3

v=employee()
print(v.a)
v=programmer()
print(v.a,v.b)
v=manager()
print(v.a,v.b,v.c)
# super keyowrd== when we have to call parent constructor with or when we call child constructor so in child constructor add super__init__