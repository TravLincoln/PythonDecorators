# Decorator = A function that extends the behavior of another function
#             w/o modifying the base function
#             Pass the base function as an argument to the decorator

#            @add_sprinkles: decorator that extends the base function of get_ice_cream()
#            get_ice_cream("vanilla")


# general format of a decorator function
def add_sprinkles(func):
    # our wrapper function will accept any number of arguments (args), and keyword arguments (kwargs)
    def wrapper(*args, **kwargs):
        print("*Sprinkles added ✨*")
        func(*args, **kwargs)
    return wrapper

def add_fudge(func):
    # our wrapper function will accept any number of arguments (args), and keyword arguments (kwargs)
    def wrapper(*args, **kwargs):
        print("*Fudge added 🍫*")
        func(*args, **kwargs)
    return wrapper


# if you would like to apply a decorator to a function, precede the function
# when you define it with @name_of_decorator
# more than one decorator can be applied to a function
@add_sprinkles
@add_fudge
def get_ice_cream(flavor):
    print(f"Here is your {flavor} ice cream 🍦")

get_ice_cream("chocolate")