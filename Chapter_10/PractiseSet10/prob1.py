# creat a class  programmer to store information of some employeee working at microsoft
class Progammars:
    company="Microsoft"
    def __init__(self,name,role,lpa,branch):
        self.name=name
        self.role=role
        self.lpa=lpa
        self.branch=branch


v=Progammars("Vinay","App Developer","23LPA","Hyd")
print(v.name,v.role,v.lpa,v.branch)
r=Progammars("Rohaan","Web Developer","19LPA","Hyd")
print(r.name,r.role,r.lpa,r.branch)
h=Progammars("Hardik","App Developer","13LPA","Del")
print(h.name,h.role,h.lpa,h.branch)


        