class User:

    def __init__(self,name):
        self.name = name
        self.is_loggedin = False

def is_authenticated_user(function):
    def wrapper(*args,**kwargs):
        if args[0].is_loggedin == True:
            return  function(*args,**kwargs)
            # wrapper(*args,**kwargs)
    return wrapper

@is_authenticated_user
def create_blogpost(user):
    return f"new {user.name}'s blog post"

new_user = User("angela")
new_user.is_loggedin = True
print(create_blogpost(new_user))