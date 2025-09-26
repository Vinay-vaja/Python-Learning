class Student:
    course="English"
    branch="CE"
    name="raju"

    def getInfo(self):
        print(f"The branch is {self.branch} and course is in {self.course}")

    @staticmethod #Use this if you don't want to pass arguments
    def Greet():
        print("Good morning")

vinay=Student()
vinay.getInfo()
vinay.Greet()