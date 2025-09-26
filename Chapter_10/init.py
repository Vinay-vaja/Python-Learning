# init() method is also known as constructor
# init() is a speical method which is first run as soon as possible as the object is created
class Student:
    Branch="CE"
    Sem="3rd"
    Skill="more than 4"

    def __init__(self,name,role,salary,skills):
        self.name=name
        self.role=role
        self.salary=salary
        self.skills=skills
        print("I am a automatically call function also known as dunder method")
        # when when creating a new object dunder method will call automatically
    def Getinfo(self):
        print(f"The branch is {self.Branch} and {self.Sem} Semester.")

vinay=Student("vinay","Cybersecurity","23 LPA","more than 5 ")
print(vinay.name,vinay.role,vinay.salary,vinay.skills)

# vinay.Branch="CSE"
# vinay.name="raju"
# vinay.salary="12k per day" # direct object make and print 
# print(vinay.name,vinay.salary,vinay.Skill)