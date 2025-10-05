x=("masala",'lemon','ginger')

y=enumerate(x)

list1=list(y)

print(list1)


list = [{'name':'aman','age':24},
        {'name':'rahul','age':25},]


for i in list:
    print(i['name'] , i['age'])

for index, item in enumerate(list, start=1):
    print(index, item['name'], item['age'])