# Write a class Train which has a method book a ticket,get status and getfare information 
from random import randint
class Train:

    def __init__(self,TrainNo):
        self.TrainNo=TrainNo
    def book(self,fro,to):
        print(f"Ticket is booked in {self.TrainNo}: from {fro} to {to}")
    def getStatus(self):
        print(f"Train No:{self.TrainNo} is running on time")
    def getFare(self,trainno,fro,to):
        print(f"Ticket fair in Train No:{self.TrainNo} from {fro} to {to} is {randint(222,555)}")


t1=Train(19119)
t1.book("Junagadh","somnath")
t1.getStatus()
t1.TrainNo=22957
t1.getFare(22957,"junagadh","ahmedabad")
