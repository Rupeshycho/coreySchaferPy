import my_module

courses = ['History', 'Math', 'Physics', 'Compsci']

index = my_module.find_index(courses, 'Math')
print('Our index: ',index)

import my_module as mm 

index2 = mm.find_index(courses, 'Physics')
print(f'Index is at: {index2}')

from my_module import find_index

index3 = find_index(courses,'Compsci')
print(f'Index of compsci: {index3}')


from my_module import find_index, test

index3 = find_index(courses,'Compsci')
print(f'Index of compsci: {index3}')
print(test)

from my_module import find_index as fi, test

index3 = find_index(courses,'Compsci')
print(f'Index of compsci: {index3}')
print(test)

from my_module import * 


index4 = find_index(courses,'Pysics')
print(f'Index of compsci: {index4}')
print(test)

#where the actuall my_module is 
# import sys
# sys.path.append("C:\Users\Rupes\OneDrive\Desktop\coreySchaferpy\Modules And Standard Library\my_module.py")
# print(sys.path)


import random, math
import datetime
import calendar
random_course = random.choice(courses)

print(f'Random Values: {random_course}')

rads= math.radians(90)
print(rads)
print(math.sin(rads))

print(datetime.date.today())

print(calendar.isleap(2020))

import os
print(os.getcwd())
print(os.getppid())
print(os.__file__)



import antigravity