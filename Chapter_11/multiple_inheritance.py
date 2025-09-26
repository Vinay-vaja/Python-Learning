class Employee: #Base class
    company="logistic"
    name="raju"
    salary="12LPA"
    language="python"
    def show(self):
        print(f"The name is {self.name} and salary is {self.salary} ")

class Coder:
    company="TCs"
    name="rajesh"
    skill="all "

    def projects(self):
        print(f"{self.name} is work on many projects with {self.skill} skill")




class Programmer(Employee , Coder): #child or derived class //multiple inheritance
    company="logistic info"
    name="raju"
    salary="12LPA"
    
   
    def showLang(self):
        print(f"The name is {self.name} and he is good at {self.language} language")


a=Employee()
b=Programmer()
print(a.company,b.company)
b.show()
b.showLang()
