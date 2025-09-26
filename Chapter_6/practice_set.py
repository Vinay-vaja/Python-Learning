# 1.write a program to find the greatest of 4 numbers 
# a=int(input("Enter the number 1 here:"))
# b=int(input("Enter the number 2 here:"))
# c=int(input("Enter the number 3 here:"))
# d=int(input("Enter the number 4 here:"))

# if(a>b and a>c and a>d):
#     print("a is greatest",a)
# elif(b>a and b>c and b>d):
#     print("b  is greatest",b)
# elif(c>a and c>b and c>d):
#     print("c is greatest",c)
# elif(d>a and d>b and d>c):
#     print("d is greatest",d)
# elif(a==b==c==d):
#     print("all numbers are same")


# 2. student is pass or fail if above 40% then it pass for 3 subjects

# marks1=int(input("Enter mark 1:"))
# marks2=int(input("Enter mark 2:"))
# marks3=int(input("Enter mark 3:"))

# total_percentage=(marks1+marks2+marks3)/3
# print(total_percentage)

# if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
#     print("Student is pass in the exam",total_percentage)

# else:
#     print("Student is fail in the exam",total_percentage)

# 3. in keyword in python ex
# p1 = "Make a lot of money"
# p2 = "buy now"  
# p3 = "subscribe this"  
# p4 = "click this"
 
# message = input("Enter your comment:")

# if((p1 in message) or (p2 in message)or(p3 in message)or(p4 in message)):
#     print("Yaa this comment is a spam")

# else:
#     print("This comment is not a spam")

# 4.in a string 10 char inside or not 
# username = input("Enter username: ")

# if(len(username)<10):
#     print("Your username contains less than 10 characters")
# else:
#     print("Your username contains more than or equal to 10 characters")

# 5 . list check with condittional

# li=["vinay","raju","haresh","prince"]

# name = input("Enter your name here:")
# if(name in li):
#     print("Yaa name is present in the list")
# else:
#     print("Name is not present in the list")

# 6 result grading
# marks=int(input("Enter your marks here:"))

# if(marks<=100 and marks>=90):
#     grade="Ex"
# elif(marks<90 and marks>=80):
#     grade="A"
# elif(marks<80 and marks>=70):
#     grade="B"
# elif(marks<70 and marks>=60):
#     grade="C"
# elif(marks<60 and marks>=50):
#     grade="D"
# elif(marks<50):
#     grade="F"

# print("Your grade is:",grade)
  
# 7 check using in

post=input("Enter word here:")  # VinAy or VINAy or any alphabet or string which contain viany is ok for this code

if("vinay" in post.lower()):
    print("Yaa vinay is present in the post")

else:
    print("Vinay is not present in the post")