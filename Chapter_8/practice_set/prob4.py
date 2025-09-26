# print the sum of first n natural number using function

def sumN(n):
    if(n==1 or n==0):
        return n
    return n+sumN(n-1)

x=int(input("Enter number here:"))
print(f"sum of first {x} natural number is = {sumN(x)}")