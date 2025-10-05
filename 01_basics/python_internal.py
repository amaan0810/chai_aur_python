x=10
y=x

print("x = ",x)
print("y = ",y)

x=15
print("x = ",x)
print("y = ",y)

import sys

print(sys.getrefcount(24601))
print(sys.getrefcount('amaan'))

#python vaiarble does not have datatypes 
#the varaible pointng the memeory location , the memory location has datatype (1.e objects)

a=5
b=2

a=a+2
#a=a+2
#a=5+2
#a is assigned to new object 7 ,new memory location
print(a)



list1=[1,2,3]
list2=list1

print(list1)
print(list2)

list1='amaan'
print(list1)
print(list2)

list1=[1,2,3]

list1[0]=33


print(list1)
print(list2)

l1=[1,2,3]
l2=l1

print(l1)
print(l2)

l1[0]=44

#since refrence is same so both point to the same the memory location 
print(l1)
print(l2)

p1=[1,2,3]

p2=p1

p2=[1,2,3]

print(p1)
print(p2)

p1[0]=55

#sice list is muatable we have overider the p2 with a completey new obejct form the memoery os p1, p2 is different 

print(p1)
print(p2)

#copy
h1=[1,2,3]
h2=h1[:]


import copy
c1=[1,2,3]
c2=copy.copy(c1)


m=[1,2,3]
n=m

print(m==n)
print(m is n)

n=[1,2,3]
print(m==n)

print(m is n)


