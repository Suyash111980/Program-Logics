# a decorator is function tha modifies or extends the behvaiour of another function without changing its og code 

def greet():
    print("Hello !")


# def execute(func):
#     print("______")
#     func()
#     print("______")


# execute(greet)    


def my_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

op=my_decorator(greet)
op()


@my_decorator
def xyz():
    print("Hello im xyz")

xyz()    

import time as t 
def calculate_time(func):
    def wrapper():
        start=t.time()
        func()
        end=t.time()
        print("Time is :",end-start)    
    return wrapper




@calculate_time
def task():
    t.sleep(3)
    print("Task completed !")

task()