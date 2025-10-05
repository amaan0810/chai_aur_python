def sum_all(*args):
    return sum(args)

print(sum_all(1,23,45))


def print_kwargs(**kwargs):
    for key,item in kwargs.items():
        print(f" {key} : {item}",end="\n")


print_kwargs(name="amaan",age="21")