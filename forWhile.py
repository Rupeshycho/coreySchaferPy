nums = [1,2,3,4,5]

for num in nums: 
    print(num)


print("2nd Loop")

for num in nums: 
    if num ==3: 
        print("found", num)
        break
    print(num)


print("3rd Loop")
for num in nums: 
    if num ==3 : 
        print("Found!")
        continue
    print(num)

print("4th Loop")


for num in nums: 
    for letter in 'abc':
        print(num, letter)

print("5th loop")

for i in range(10):
    print(i)
print("6th loop")

for i in range(1,11):
    print(i)

print("7th loop")
x = 0 
while x< 10:
    if x == 5:
        break
    print(x) 
    x+=1

print("---While truee---")

x=2
while True:
    
    if x==5:
        break
    print(x)
    x +=1

for i in (1,2,3,4,5):
    print("Round: ",i)


print("---items ---")
items = (1,2,3,4,5)
for num in  items:
    print(f'Round: {num}')


for i in "python":
    print(i)

dict= {"name":"Rupesh", "age":21}
for key,value in dict.items():
    print(key,value)

for  i in range(5):
    print(i)

for i in range(1,5):
    print(i)

str = "python"
for i,j in enumerate(str):
    print(i,j)

for i in enumerate(str):
    print(i)