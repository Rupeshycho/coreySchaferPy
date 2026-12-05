student = {'name': 'John', 'age':21, 'courses': ['Math', 'CompSci']}

student['phone'] = 9819961413
student['name'] = 'Rupesh'

print(student)

#accessing the value of the key 'name' in the dictionary student
print(student['name']) 

print(student['courses'])

#variable_name.get(key, default_value) : get the value of the key in the dictionary if the key is not present then return the default value
#get prints  None if the key is not present in the dictionary
print(student.get('name'))

print(student.get('Gender', 'Not Found'))
student.update({'name': 'Manisha', 'age': 22, 'phone': 9819961413})
print(student)

del student['age']
print(student)

student['age'] = 21
print(student)

age = student.pop('age')

student.update({'Gender': 'Male', 'School': 'KMC'})
print(student)
print(age)


print(len(student)) #len prints the number of key-value pairs in the dictionary

print(student.keys())
print(student.values())

print(student.items())


for key, values in student.items(): 
    print(f'{key} {values}')