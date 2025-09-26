# 1.write a program to creat a dictionary of hindi words with values as their english translation provide user with an option to look it up
# words={
#     "madad":"Help",
#     "kursi":"Chair",
#     "billi":"Cat",
#     "safarjan":"apple",
#     "kapde":"clothes"

# }

# word = input("Enter the word you want to meaning of :");
# print(words[word])

#2 write  a program to input 8 numbers from the user and  print only unique numbers
# nums=set()
# num=int(input("Enter number 1 here:"))
# nums.add(num)
# num=int(input("Enter number 2 here:"))
# nums.add(num)
# num=int(input("Enter number 3 here:"))
# nums.add(num)
# num=int(input("Enter number 4 here:"))
# nums.add(num)
# num=int(input("Enter number 5 here:"))
# nums.add(num)
# num=int(input("Enter number 6 here:"))
# nums.add(num)
# num=int(input("Enter number 8 here:"))
# nums.add(num)
# print(nums)

#3.can set containt 18 with int or string
# s=set()
# s.add(18)
# s.add("18")
# print(s)

#4.what is the length of set
# s=set()
# s.add(11)
# s.add(11.0)
# s.add("11")
# print(s)  #2 length

#5.what is the type of s 

# s={}  # it is a basically dict tpye not a empty set 
# print(type(s))

#6.creat an empty dictonary to allow 4 firends to enter their favourite language as value and use key as thier name and consider all the names are unique
# d={}

# name=input("Enter friend name:")
# lang=input("Enter languag name:")
# d.update({name:lang})

# name=input("Enter friend name:")
# lang=input("Enter languag name:")
# d.update({name:lang})

# name=input("Enter friend name:")
# lang=input("Enter languag name:")
# d.update({name:lang})

# name=input("Enter friend name:")
# lang=input("Enter languag name:")
# d.update({name:lang})

# print(d)

#7.can you change the value inside a list which is contain in set S
s={8,7,12,"vinay",(22,7,6)}
print(s)  # set is mutable so inside must be all elements are mutable 

