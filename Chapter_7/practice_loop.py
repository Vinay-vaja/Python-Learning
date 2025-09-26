# 1.multiplication table of a give number

# a=int(input("Enter the number:"))

# # for i in range(1,11):
# #     print( a,"X",i,"=",a*i)
# #     i += 1

# for i in range(1,11):
#     print(f"{a} X {i} = {a*i}")
#     i += 1

# 2.greet which have name start with s

# l=["subbhash","satish","raju","vinay","shivani","prince","krina"]

# for name in l:
#     if(name.startswith("s")):
#         print(f"Hello {name}")

#3 using  while loop table print
# n=int(input("Enter the number here:"))
# i=0
# while(i<11):
#     print(f"{n} X {i} = {n*i}")
#     i +=1

# 4.prime or not 

# n=int(input("Enter the number here:"))

# for i in range(2,n):
#     if(n%i)==0:
#         print("Given number is not a prime number ")
#         break

# else:
#         print(f"{n} is a prime number ")


# 5.print the sum of first n 
# n=int(input("Enter the number here:"))
# i=1
# sum=0

# while(i<=n):
#     sum += i
#     i += 1
# print(sum)

# 6 factorial of a number using for loop

# n=int(input("Enter number here:"))
# fact=1
# for i in range(1,n+1):
#      fact*=i

# reverse multiplication table

# print(f"{n}!={fact}")
a=int(input("Enter number here:"))
for i in range(1,11):
    print(f"{a} X {11-i} = {a*(11-i)}")

