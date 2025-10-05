file =open('test.py','w')

try:
    file.write("hello world")
except Exception as e:
    print("there is an error")
    print(e)
finally:
    file.close()


with open('test.py','w') as file:
    file.write("hello world with context manager")