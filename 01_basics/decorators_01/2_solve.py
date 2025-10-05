def debuggers(func):
    def wapper(*args, **kwargs):
        result=func(*args,**kwargs)
        args_value=', '.join(str(args) for arg in args)
        kwargs_value=", ".join(f"{k}={v}" for k,v in kwargs)
        print(f"{func.__name__} wiht {args_value} and {kwargs_value} is called ")
        return result
    return wapper

@debuggers
def greet(name, greet="Hello"):
    print(f"{greet}, {name}")

greet("amaan")