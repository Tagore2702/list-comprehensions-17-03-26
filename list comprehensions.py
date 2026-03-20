#list comprehension:every list acn be re written as for loop but every for loop cant be written as list
'''a=["codegnan","python","course"]
b=str(a)
print(b.upper())
for i in a:
    print(i.upper(),end=" ")'''
'''a=["vij","hyd","viz"]
b=[i.title()for i in a]
print(b)'''
'''a=[2,3,4,5,6,7,8]
b=[i*i for i in a]
c=[i**2 for i in a]
d=[pow(i,2) for i in a]
print(b)
print(c)
print(d)'''
'''a=["apple","mango","banana","kiwi","berry","grapes"]
b=[i for i in a if "a"in i]
print(b)'''
'''a=[i*i if i%2==0 else for i in range(21)]
print(a)'''
'''a=[1,2,3,4,5,6]
b=[6,5,4,3,2,1]
c=[a[i]+b[i] for i in range(6)]
print(c)
d=[a[i]+b[i] for i in range(len(a))]
print(d)'''


