class Students:

    def __init__(self ,name,year,grade):
        self.name=name
        self.grade=grade
        self.year=year

    def getDetails(self):
         print(self.name)
         print(self.year)
         print(self.grade)

vinay = Students("vinay","2nd","500000000")
print(vinay.grade)

vinay.getDetails() 

