# write a program to read the text from a file poems.txt and find out weather it contains the word twinkle
f=open("PractiseSet9/poem.txt")
content = f.read()
if("Twinkle " in content):
    print("The word twinkle is present in the content")
else:
    print("The word twinkle is not present in the content")
f.close()