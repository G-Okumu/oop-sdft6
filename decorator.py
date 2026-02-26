def logger(func):
    def wrapper(*args, **kwargs):
        print("Before the function is called.")
        func(*args, **kwargs)
        print("After the function is called.")
    return wrapper


# we want to log a function call without modifying the original function
# @logger # decorator syntax to apply the logger decorator to the greeting function

# @logger
# def greeting():
#     print("Hello, World!")

@logger
def calculate_sum(a, b):
    print(f"The sum of {a} and {b} is {a + b}")
    
   
@logger 
def accept_names(name, name2, name3):
    print(f"Hello {name}, {name2}, and {name3}!")


# greeting()


calculate_sum(7, 8)

accept_names("Alice", "Bob", "Charlie")




    def my_decorator(func):
        class Property:
            def __get__(self, instance, owner):
                return func(instance)
            
            def __set__(self, instance, value):
                if value < 18:
                    raise ValueError("Age cannot be less than 18")
                else:
                    instance._age = value
        
        return Property()