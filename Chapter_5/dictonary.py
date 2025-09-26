marks={
    "vinay":100,
    "raju":93,
    "prince":78,
    "list":[1,2,9,8]
}
# dict is onorder,mutable,indexed,cannot contain duplicate keys
print(marks,type(marks))
print(marks["prince"])

print(marks.items()) # tuple na form ma print 
print(marks.keys())
print(marks.values())

marks.update({"vinay":99})
print(marks)

print(marks.get("prince"))
print(marks.get("raju2")) #return none or print none
# print(marks["raju2"]) #thrwo an errror
marks.pop("prince")
print(marks)

marks.popitem() # remove and return last item of the dict

