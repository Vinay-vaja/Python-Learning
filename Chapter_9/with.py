# f=open("Chapter_9/newfile.txt")
# print(f.read())
# f.close()

# same work you can done with this
with open("Chapter_9/newfile.txt") as f:
    print(f.read())

# you dont have explicitly write close file