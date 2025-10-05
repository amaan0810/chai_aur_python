x=2
y=3
z=4

# power
x=x**y
print(x)


#operator precedence
x=2+3*4
print(x)

# as per industry standard operator precedence we should use paranthesis to make it clear
x=(2+3)*4
print(x)


x=40+2.23
print(x)
print(type(x))


#as per industry standard we should alwasy use same type of data in a single expression
#python will convert the int to float and then do the operation explicitly
x=40+2.23

#but you can do this
x=40+int(2.23)

#or
x=float(40)+2.23


x+1,y*2
print(x,y)

#python can handle very large integers
print(2**1000)

#python has round function to round the float to specific decimal places
print(round(2.6753333333333,2))


#repr vs str vs print

print(repr('chai'))
print(str('chai'))
print('chai')

#True and False are keywords in python and they are case sensitive and have values 1 and 0 respectively
print(True+True)
print(True+False)
print(False+False)  

print(1 == 2<3)
# chained comparison this is equivalent to (1==2) and (2<3) so the result is false

print(1<2<3)

import math

#math module has many useful functions for mathematical operations
#floor function returns the largest integer less than or equal to a given number 
print(math.floor(2.9))
print(math.floor(-2.9))
print(math.floor(2.1))

print(math.trunc(2.9))

print(int('1010',2))
print(int('64',8))


#bitwise operators
x=1 # binary 0001
y=2 # binary 0010

print(x<<1) # left shift operator 0010
print(x>>1) # right shift operator 0000

print(x|y)  # bitwise OR operator 0011
print(x&y)  # bitwise AND operator 0000
print(x^y)  # bitwise XOR operator 0011
print(~x)   # bitwise NOT operator 1110 (in 4 bits representation


import random
print(random.random()) # random float between 0 and 1
print(random.randint(1,10)) # random integer between 1 and 10 inclusive
print(random.choice(['apple','banana','cherry'])) # random choice from a list
print(random.sample(range(1,100),5)) # random sample of 5 unique numbers



l1=[1,2,3]
random.shuffle(l1) # shuffles the list in place
print(l1)

print(0.1+0.1 + 0.1 - 0.3) # False due to floating point precision issues

from decimal import Decimal

x=Decimal('0.1')
y=Decimal('0.3')
print(x+x+x+y) # True

from fractions import Fraction  
x=Fraction(1,3)
y=Fraction(2,3)
print(x+x==y) # True


#set
s1={1,2,3}
s2={3,4,5}
print(s1|s2) # union
print(s1&s2) # intersection
print(s1-s2) # difference
print(s1^s2) # symmetric difference

print(s1- {1,2,3}) # empty set

print(type({})) # dict
print(type(set())) # set