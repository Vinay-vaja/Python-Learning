# 2.Write a class calculator which is capable to finding sqare , cube and sqare root of a number 
class Calculator:
    def __init__(self,n):
        self.n=n
    def sqare(self):
        print(f"The sqare of a {self.n} is :{self.n * self.n}")
    def cube(self):
        print(f"The cube of a {self.n} is :{self.n * self.n * self.n}")
    def sqareRott(self):
        print(f"The sqare root of a {self.n} is : {self.n **1/2 }")

    @staticmethod  #i dont want to pass self so use it
    def hello():
        print("Hello there!")

a=Calculator(4)
a.sqare()
a.cube()
a.sqareRott()
a.hello()

        
        