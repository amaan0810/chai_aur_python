def power_number(n,x):
    result=1
    while x>0:
        result*=n
        x=x-1
    return result

print(power_number(4,2))
    

