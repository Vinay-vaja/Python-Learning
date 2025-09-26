'''
1 for snake
-1 for water
0 for gun

'''
import random


computer=random.choice([1,0,-1])
youstr=input("Enter your choice here:")
youDict={"s":1,"w":-1,"g":0}

reverseDict={1:"s",-1:"w",0:"g"}
you=youDict[youstr]

print(f"you choose {reverseDict[you]} and computer chooose {reverseDict[computer]}")

if(computer==you):
    print("It's a Draw")
else:
    if(computer==-1 and you==1):
        print("User Win")
    elif(computer==-1 and you==0):
        print("User loose")
    elif(computer==1 and you ==-1):
        print("User Loose")
    elif(computer==1 and you==0):
        print("User win")
    elif(computer==0 and you==1):
        print("user win")
    elif(computer==0 and you==-1):
        print("User Loose")
    else:
        print("Something went wrong")
    