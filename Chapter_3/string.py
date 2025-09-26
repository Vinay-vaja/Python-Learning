# string is immutable (not update or change in available)
name="vinay"
name1='vinay'
name2='''vinay'''
print(name,name1,name2)

nameShort=name[0:3]  # 0 to 3 but 3 exclude in string 
print(nameShort)

fullName="vinayvaja"
print(fullName[0:3])
print(fullName[-6:-9])

print(fullName[0:9:2])  # 0 to 9 length ma 2 2 skip kari ne character print thatha jai 
print(fullName[0:])
print(fullName[:9])

course="hare krishna"
print(len(course))
print(course.startswith("har")) #true or false
print(course.endswith("na"))

print(course.capitalize()) # only first letter of the given string will be capitalized
print(course.title())  #first letter of each word will be capitalized
print(course.upper())
print(course.lower())
print(course.replace("krishna","ram"))

myname="hello ji\n i am a\n vinay vaja"
print(myname.upper())