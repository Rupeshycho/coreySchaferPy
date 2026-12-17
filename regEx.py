import re

#Email finding  valid 
#UPPERCASE LETTER [A-Z]
#lowercase letter [a-z]
#Numbers [0-9]

pattern = "[a-zA-Z0-9]+@[a-zA-Z]+\.(com|edu|net)"

user_input = input("Enter the Email: ")
if (re.search(pattern,user_input)):
    print("Valid Email")
else:
    print("Invalid")


#Replacing a specific part of string 
import re 

pattern = r"(\d\d\d)-(\d\d\d)-(\d\d\d\d)"
new_pattern = r"\1\2\3"
user_input=  input("Enter the number with - eg 981-1233-1233: ")
new_user_input = re.sub(pattern, new_pattern, user_input)
print(f'New User Input: {new_user_input}')