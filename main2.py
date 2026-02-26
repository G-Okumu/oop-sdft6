# Encapsulation
# Private and Protected

# protected use single under score - can also be accessed in child classes/ subclasses
# private use double under score - is only accessed within the class defined


class Person:
    def __init__(self, id_no, name):
        self.id_no = id_no
        self._name = name # protected
        
    # @property
    # def name(self):
    #     return self.__name # exposing the private attribute


class Profile(Person):
    def __init__(self, id_no, name, age, next_of_kin, beneficiary):
        super().__init__(id_no, name)
        self.age = age
        self.next_of_kin = next_of_kin
        self.beneficiary = beneficiary

class Bank:
    def __init__(self, balance, Person):
        self.balance = balance
        self.Person = Person
        
def changes_persons_name(person_obj, new_name):
    person_obj.name = new_name
    
        
        
        
person_a = Person(34, "Jill")

person_a.age = 45 # this is misuse.
print(person_a.id_no)

# changes_persons_name(person_a, "George")

# print(person_a.name)

#############################################################

## Create the profile

person_a_profile = Profile(4566772, "Jill", 45, "Marion", "Julius")
print(person_a_profile._name)
