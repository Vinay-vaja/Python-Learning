# write a function to find the gretest of three numbers
def greatestOf3():
    a=int(input("Enter 1st number here:"))
    b=int(input("Enter 2nd number here:"))
    c=int(input("Enter 3rd number here:"))

    if(a>b and a>c):
        print(f"{a} is greatest")
    elif(b>a and b>c):
        print(f"{b} is greatest")
    elif(c>a and c>b):
        print(f"{c} is greatest")
    elif(a==b==c):
        print(f"All number are equal  to {a}")


greatestOf3()