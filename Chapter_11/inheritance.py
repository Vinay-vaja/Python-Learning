class Employee: #Base class
    company="logistic"
    name="raju"
    salary="12LPA"
    def show(self):
        print(f"The name is {self.name} and salary is {self.salary} ")

# class Programmer:
#     company="logistic info"
#     def show(self):
#         print(f"The name is {self.name} and salary is {self.salary} ")

#     def showLang(self):
#         print(f"The name is {self.name} and he is good at {self.language} language")

class Programmer(Employee): #child or derived class
    company="logistic info"
   
    def showLang(self):
        print(f"The name is {self.name} and he is good at {self.language} language")


a=Employee()
b=Programmer()
print(a.company,b.company)
