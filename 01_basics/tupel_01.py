#Tuples in Python
#Tuples are similar to lists, but they are immutable (cannot be changed after creation)
#Tuples are defined using parentheses ()
#Tuples can contain mixed data types
#Tuples support indexing and slicing like lists


tea_varieties=("lemon","ginger","masala","cardamom")
print(tea_varieties)

#indexing
print(tea_varieties[0])
print(tea_varieties[1])
print(tea_varieties[-1])

#slicing
print(tea_varieties[0:2])
print(tea_varieties[1:])    

#changing a tuple is not possible
#tea_varieties[0]="black"  #this will give an error

#but we can reassign the variable to a new tuple
tea_varieties=("black","green","masala","cardamom")
print(tea_varieties)

