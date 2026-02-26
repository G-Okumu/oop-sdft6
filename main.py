# create a table;
# a class is a blueprint of an object(a template for creating objects);


# creating empty class
class Table:
    number_of_legs = 4 # class attribute
    
    VALID_SHAPES = ["Rectangle", "Square", "Circle"]
    
    def __init__(self, material, shape, color=None):
        self.material = material
        self.shape = shape
        self.color = color # optional
        
    # instance method
    def change_color(self, new_color):
        self.color = new_color
        
    def change_shape(self, new_shape):
        # validation to check if the new shape is valid
        if new_shape not in self.VALID_SHAPES:
            print(f"Invalid shape: {new_shape}. Valid shapes are: {self.VALID_SHAPES}")
            return
        self.shape = new_shape
        
    # class method example
    @classmethod
    def change_number_of_legs(cls, new_number):
        cls.number_of_legs = new_number
        
        
        
    # class and instance attributes
    # class attribute is shared by all instances of the class; it is defined outside the __init__ method;
    # instance attribute is unique to the specific object being created. once an attribute is assigned, the value cannot be accesssed by another instance
    
    
    
    
    
# lets create the table object
# objects created out of the class are called instances of the class;
# instance of a class is called an object;

# print(dir(Table))  # to see the attributes and methods of the class

table1 = Table(shape="Rectangle", material="Wood") # first table
table1.color="White"

print(f"Table 1 has {table1.number_of_legs} legs") # accessing class attribute using the instance of the class

# __init__(self, Blue, Wood, Round) # constructor method that initializes the attributes of the class when an object is created
table2 = Table("Plastic", "Square", "Red") # second table

# print(hasattr(Table, "__init__"))


print(table1.color)
print(table1.material)
print(table1.shape)

print("============Table 2 props=============")
print(f"Table 2 has {table2.number_of_legs} legs") 

print(table2.color)
print(table2.material)
print(table2.shape)



## Atrribute types
## class attribute and instance attributes

table1.change_color("Black") # changing the color of table1 using the instance method
print(f"Table 1 color after change: {table1.color}")

table2.change_shape("Circle") # changing the shape of table2 using the instance method
print(f"Table 2 shape after change: {table2.shape}")


Table.change_number_of_legs(3) # changing the number of legs for all tables using the class method
print(f"Table 1 has {table1.number_of_legs} legs after change")
print(f"Table 2 has {table2.number_of_legs} legs after change")


table1.change_shape("Triangle") # trying to change the shape to an invalid shape