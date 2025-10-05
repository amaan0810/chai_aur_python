username="amaan"

def func():
    username="python_lover"
    print("inside func:",username)

func()
print("outside func:",username)


x=99

def func2(y):
    z=x+y
    return z

print(func2(2))


def f1():
    x=88
    def f2():
        print(x)
    return f2

myresult=f1()
myresult()