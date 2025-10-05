def yeild_genrator(n):
    result=[]
    for i in range(1, n+1):
        if i%2==0:
            result.append(i)

    for i in range(2,n+1,2):
        print(i)

    return result

list=yeild_genrator(10)
print(list)


def even_generator(n):
    for i in range(2,n+1,2):
        yield i

for num in even_generator(10):
    print(num)