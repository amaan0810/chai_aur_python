import time 

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Execution time: {end_time - start_time} seconds for {func.__name__} with args {args} and kwargs {kwargs}")
        return result
    return wrapper


@timer
def compute_square(n):
    return n * n


# Example usage
result = compute_square(5)
print(f"Result: {result}")

@timer 
def sleeper_func(n):
    time.sleep(n)


sleeper_func(5)