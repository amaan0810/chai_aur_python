#list in python
#list are mutable

tea_varities=["lemon","ginger","masala","cardamom"]

print(tea_varities)

#indexing
print(tea_varities[0])
print(tea_varities[1])
print(tea_varities[-1])

#slicing
print(tea_varities[0:2])
print(tea_varities[1:])

#reverse a list using slicing
print(tea_varities[::-1])

#update a list
tea_varities[0]="black"
print(tea_varities)

#the append method will give outpt ['black', 'g', 'r', 'e', 'e', 'e', 'n', 'masala', 'cardamom']
#what happens is that it takes each character of the string and adds it as a separate element in the list
tea_varities[1:2]="greeen"

print(tea_varities)

tea_varities=["lemon","ginger","masala","cardamom"]

# Now this will work as expected because we are providing a list with one element
tea_varities[1:2]=["green"]
print(tea_varities)

#removing an element from a list
tea_varities[1:2]=[]
print(tea_varities)

print(tea_varities[1:1])  #this will return an empty list
#inserting an element in a list at a specific index
tea_varities[1:1]=["ginger"]
print(tea_varities)


for tea in tea_varities:
    print(tea,end=", ")
print()

if "masala" in tea_varities:
    print("yes masala is present")
else:
    print("no masala is not present")


#append method add an element to the end of the list
tea_varities.append("green")
print(tea_varities)

#pop method removes the last element from the list and returns it
popped_tea=tea_varities.pop()
print("popped tea:",popped_tea)
print(tea_varities)

#remove method removes the first occurrence of the element from the list
tea_varities.remove("ginger")
print(tea_varities)

#insert method inserts an element at a specific index
tea_varities.insert(1,"ginger")
print(tea_varities)

#here we are assigning the reference of tea_varities to tea_varities_copy
#so both the variables point to the same list in memory
tea_varities_copy=tea_varities

#copy mehtod create a a new list wiht differnt memory reference
tea_varities_copy_1=tea_varities.copy()
print("copy of tea varities:",tea_varities_copy)



#list comprehension
squares=[x**2 for x in range(1,11)]
print(squares)