# class with attribute and creat a object a also changes its value
class demo:
    a=4

v=demo()
print(v.a)

v.a=0  #instantce attribute is set
print(v.a) # but real class attribute a was not changes in any situation 
print(demo.a)