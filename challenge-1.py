
def logging_decorator(function):
    def wrapper(*args):
        print(f"You called {function.__name__}{args}")
        result = function(*args)
        print(f"The Result is : {result}")
        return result
    return wrapper


# @logging_decorator
def a_function(*args):
    return sum(args)

@logging_decorator
def b_function(*args):
    return max(args)
    return sum(args)

# a_function(1, 2, 3)
b_function(1, 2, 3)