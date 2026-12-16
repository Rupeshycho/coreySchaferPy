# def hello_func():
#     print("Hello World")

# # print(hello_func())
# # print(hello_func())
# # print(hello_func())
# # print(hello_func())

# for i in range(0,15,2):
#     print(i,hello_func())



def hello_function(): 
    return "hello function. "

print(hello_function().upper())

def hello_func(greeting, name='YOU'): 
    return '{}, {} Function'. format(greeting, name)

print(hello_func("HIi ", "Rupesh"))

def student_info(*args, **kwargs): 
    print(args)   #tuple 
    print(kwargs)  #dictionary with a key and value 

courses = ['math', 'art']
info = {'name': 'Rupesh', 'age': 22}
# student_info('Math', 'Art', name="Rupesh", age = 22)
student_info(courses, info)
student_info(*courses, **info)


#REAL WORLD EXAMPLE

month_days = [0, 31, 28, 31, 30,31, 30, 31,31 ,30,31, 30 ,31]

def is_leap(year):
    '''Return True for leap years, False for non-leap years.'''
    return year %4 ==0 and (year % 100!=0 or year%400 ==0)

def days_in_month(year, month):
    '''Return number of days in that month in that year.'''

    if not 1 <= month <=12:
        return 'Invalid Month'

    if month ==2 and is_leap(year):
        return 29 

    return month_days[month] 

inputValue = int(input("Enter the year (eg: 2020, 1999): "))
print(is_leap(inputValue))

month_value = int(input("Enter the month in Number(1-12): "))
year = int(input("Enter the Year number too. :"))
print(days_in_month(year, month_value))