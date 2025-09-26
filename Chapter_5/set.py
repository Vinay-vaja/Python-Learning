s={} # not an empty set but empty dict
st=set() # for creat empty set use this
print(type(s))
print(type(st))

sst={2,3,1,1,14,5,6,4,62} #does not repeat the element
print(sst)

sst.add(22)
print(sst)
sst.remove(62)
print(sst)
sst.pop() # remove random element from the set
print(sst)

s1={1,2,3,4}
s2={2,4,6,8}
print(s1.union(s2)) #1 2 3 4 6 8
print(s1.intersection(s2)) #2 4
 
print({1,2}.issubset(s1))
 
print({1,2}.issubset(s2))
