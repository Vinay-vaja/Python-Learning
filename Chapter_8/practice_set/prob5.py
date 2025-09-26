'''
***
**
* print this pattern for n = 3
'''

def reverseTraingle():

    n=int(input("Enter the number of rows here:"))
    for i in range(1,n+1):
        print("*"*(n-i+1),end="")
        print("")

reverseTraingle()

def reverseTraingle2(n):
    if(n==0):
        return 
    print("*"*n)
    reverseTraingle2(n-1)

reverseTraingle2(5)
  
    
    



