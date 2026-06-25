from functools import wraps
from time import time

def my_logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} finished")
        return result

    return wrapper

def my_timer(func):
    @wraps(func)
    def wrapper_timer(*args, **kwargs):
        start_time = time()
        result = func(*args, **kwargs)
        end_time = time()
        print(f"{func.__name__} took {end_time - start_time} seconds")
        return result
    return wrapper_timer
