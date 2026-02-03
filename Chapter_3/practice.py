# # Q1.print the goodmorning message from input
# user=input("Enter the name:");
# # print("Good morning ",user)
# print(f"Hello good morning {user}")  #like js $ and `` here use f string for the print of variable


# Q2. selection name and date
# letter = ''' Dear <|Name|> 
#              you are selected 
#               in our staff on 
#                  <|Date|>'''

# print(letter.replace("<|Name|>","vinay").replace("<|Date|>","22 july 2025"))

#  # 3.detect a double space in a string 
# name = "raju is a very  good person"
# print(name.find("  "))

# # 4 remove double space and make single space looks normal
# name = "raju is a very   good  person"
# print(name.replace("  "," "))
# strings are immutable which means that you caot change them by runnig fuction on them

# 5.escape sequence char no user kari perfects string banavi
letter = "Dear raju,\n \tYour  knowledge is very useful\n Thanks!";
print(letter)