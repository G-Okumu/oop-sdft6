class Person:
    
    def __init__(self, name, age):
        self.name = name
        # self.validate_age(age)
        self._age = age

    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if value < 18:
            raise ValueError("Age cannot be less than 18")
        else:
            self._age = value
    
    
    # @my_decorator
    # def age_setter(self, value):
    #     self._age = value
        
    
    # def set_age(self, new_age):
    #     self.validate_age(new_age)
    #     self.age = new_age
    
    # def validate_age(self, age):
    #     if age < 18:
    #         raise ValueError("Age cannot be less than 18")
        



# Getters and Setters



person1 = Person("John", 123)

print(person1.age)

person1.age = 12

# person1.set_age(12)


# person1.set_age(17) # trying to set age less than 18

# print(person1.name)

# person2 = Person("Joy", 21)



