str="python"

reversed_string=""

for char in str:
    reversed_string=char+reversed_string

print(reversed_string)

# or we can also use slicing
print(str[::-1])