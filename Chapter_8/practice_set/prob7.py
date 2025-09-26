# write a python function to remove a given word from a list and strip it at the same time 

# def remo(l,word):
#     for item in l:
#         l.remove(word)
#         return l

# l=["vinay","raju","rohan","en"]
# print(remo(l,"en")) //only remove en named string 

def remo(l,word):
    n=[]
    for item in l:
       if not(item==word):
           n.append(item.strip(word))

    return n

l=["vinay","raju","rohan","an"]
print(remo(l,"an"))