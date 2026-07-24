def decorator(func):
    def wrapper():
        print(" i am a about to execute to execute a function.......")
        func()
        print("i have executed this function....")
    return wrapper

@decorator
def say_hello():
    print("hello world")



say_hello()
# f = decorator(say_hello)
# f()