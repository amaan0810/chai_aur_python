my_list=[1,2,3,4,5]

my_list_iter=iter(my_list)

print(my_list_iter)

print(my_list_iter.__next__())

print(my_list_iter)

f=open("hello.py")
print(f.readline())

print( f is iter(f))

print(my_list is my_list_iter)

for i in my_list_iter:
    print(i)


for line in f:
    print(line)