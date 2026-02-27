class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
class UserManager:
    users = []
    
    @classmethod
    def create_user(cls, name, age):
        new_user = User(name, age) # instance of the user
        cls.users.append(new_user)
        print(f"user created successfully")