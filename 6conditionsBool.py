if True: 
    print("Conditional was true")

if False: 
    print("Conditionall is false ")

language = "Java"

if language =="Python ":
    print("Language is python")
elif language == "Java":
    print("Language is java")
else:
    print('NO match')



user = 'Admin'
logged_in = True   
if user == 'Admin' and logged_in ==True: 
    print('Admin Page ')
else: 
    print("Bad credentials!!")

logged_in = False
if user == 'Admin' or logged_in: 
    print("Admin Page")

if not logged_in: 
    print('Please Log in ')
else: 
    print('Welcome')
if logged_in !=True: 
    print('Logged in (false) runs here  ')

#Object identity is 

a = [1,2,3]
b = [1,2,3]
print("Id of a ", id(a))
print("Id of b ", id(b))
print(id(str))
print(a is b)
print(id(a) == id(b))

condition  =  False
if condition :
    print("Evaluated to True ")
else :
    print("Evaluated to Fasle")


condition  =  None
if condition :
    print("Evaluated to True ")
else :
    print("Evaluated to Fasle")


condition  =  0
if condition :
    print("Evaluated to True ")
else :
    print("Evaluated to Fasle")

condition  =  1
if condition :
    print("Evaluated to True ")
else :
    print("Evaluated to Fasle")

#Except 0 every number evaluated to True
condition  =  10
if condition :
    print("Evaluated to True ")
else :
    print("Evaluated to Fasle")

condition  =  -10
if condition :
    print("Evaluated to True ")
else :
    print("Evaluated to Fasle")



condition  =  []
if condition :
    print("Evaluated to True ")
else :
    print("Evaluated to Fasle")


condition  =  ' '
if condition :
    print("Evaluated to True ")
else :
    print("Evaluated to Fasle")

condition  =  {}
if condition :
    print("Evaluated to True ")
else :
    print("Evaluated to Fasle")


condition  =  'Test'
if condition :
    print("Evaluated to True ")
else :
    print("Evaluated to Fasle")

