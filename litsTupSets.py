from pyparsing import nums


courses = ["History", "Math", "Physics", "CompSci"]

print(len(courses)) #len prints the lenght of the list 

print(courses[0]) #prints the first element of the list

print(courses[-1]) #unlike R it prints the last element  by starting with -1 but in R it starts with 0 and to print the last element we use length(courses) -1 


print(courses[0:2]) #prints the first two elements of the list 

print(courses[:2]) #prints the first two elements of the list
print(courses[2:]) #prints the elements from index 2 to the end of the list

courses.append("Art") #adds an element to the end of the list 

print(courses) #new list with ARt 

courses.insert(-1,'IT')
print(courses)

courses.insert(2,'AI engg')
print(courses)

courses = ["History", "Math", "Physics", "CompSci"]
courses_2 = ["Education", "Geography"]



#insert takes two arguments first is the index and second is the value to be inserted at that index 
courses.extend(courses_2) #extend adds the elements of the second list to the first list
print(courses) #new list with the elements of courses_2 added to the end of courses

courses_2.extend(courses)
courses.remove("Math")
print(courses)


popped_c = courses.pop()
print("popped c",popped_c)

print(courses)
print("courses pop",courses.pop())
print(courses)

print("reverse".center(40,"-"))
courses=['History', 'Math', 'Physics', 'CompSci', 'Education', 'Geography']
courses.reverse()
print(courses )

courses.sort()
print(courses)

nums = [1,5,2,4,3]
print("nums = ",nums)
print(min(nums))
print(max(nums))
print(sum(nums))

nums.sort()
print(nums)

nums.sort(reverse=True)
print(nums)

sorted_courses =sorted(courses)
print("sorted courses",sorted_courses)

courses = ['History', 'Math', 'Physics', 'CompSci', 'Education', 'Geography']

print("CompSci index at: ",courses.index("CompSci")) #prints the index of the element in the list

print("math is in courses? ","Math" in courses)

for item in courses: 
    print(item)

for index, course in enumerate(courses, start =1): #enumerate returns the index and the value of the list
    print(index,course)


courses_str = ' - '.join(courses) #join joins the elements of the list into a string with the specified separator
print(courses_str)

courses = ['History', 'Math', 'Physics', 'CompSci', 'Education', 'Geography']
new_list = courses_str.split(' - ') #split splits the string into a list with the specified separator
print(new_list)

#Tuples are immutable and cannot be changed once created.
#  They are defined using parentheses () instead of square brackets [].


list_1 = ['History', 'Math', 'Physics', 'CompSci', 'Education', 'Geography']
tuple_1 = ('History', 'Math', 'Physics', 'CompSci', 'Education', 'Geography')

print("list_1 = ",list_1)
print("tuple_1 = ",tuple_1)

list_1[0] = 'Art' #lists are mutable and can be changed
print("list_1 = ",list_1)



tuple_1 = ('History', 'Math', 'Physics', 'CompSci')
tuple_2 = tuple_1

print("tuple_1 = ",tuple_1)
print("tuple_2 = ",tuple_2)

# tuple_1[0] = 'Art' #tuples are immutable and cannot be changed
# print("tuple_1 = ",tuple_1)



#sets are the unordered collection of unique elements. They are defined using curly braces {} instead of square brakets [] or parentheses ().
cs_courses = {'History' , 'Math', "Physics", 'Compsci', 'Math'}
print("cs_courses = ",cs_courses) 

print('Math' in cs_courses) #checks if the element is in the set

art_courses = {'History' , 'Math', "Art", 'Design'}

print(cs_courses.intersection(art_courses))
print(cs_courses.difference(art_courses))
print(cs_courses.union(art_courses))


#Empty lists 
empty_list = []   
empty_list = list() #  list() create empty list  
#empty tuples 
empty_tuple = () #() means an empty tuple 
empty_tuple = tuple()  #tuple() means an empty tuple 


#Empty sets 
empty_set = {}  #This is not an empty set, it is an empty dictionary. 
empty_set = set() #This is an empty set.