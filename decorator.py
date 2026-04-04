import time

def time_delay(func):
    def wrapper(*args, **kwargs):
        # print(f"Waiting 5 seconds before executing {func.__name__}...")
        time.sleep(5)
        return func(*args, **kwargs)
    return wrapper
