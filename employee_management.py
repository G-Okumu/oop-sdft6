class Employee:
    
    employees = []
    
    def __init__(self, id, first_name, last_name):
        self.id = id
        self.__first_name = first_name
        self.__second_name = last_name
        # The below will give all projects under an employee
        # an emplyee can have many projects
        Employee.employees.append(self) # keep track of intances created
        self.project = [] # defined one to many relationship entity btn employee and projects
        
    
    @classmethod
    def get_all_employees(cls):
        pass # write a method that returns all employees instances for this class
    
    
    @property
    def first_name(self):
        return self.__first_name
    
    
    @property
    def last_name(self):
        return self.__second_name
    

class EmployeeDetails:
    def __init__(self, employee_id, address, age, residence):
        self.employee_id = employee_id # composition
        self.address = address
        self.age = age
        self.residence = residence
    
    
    
class Department:
    def __init__(self, id, address):
        self.id = id
        self.address = address
        # one - to - many : one department can have many employees
        self.employees = []
        
    
class Project:
    def __init__(self, id, project_name):
        self.id = id
        self.project_name = project_name
        # to get all emplyees per prject, we need to associate project and employee.
        # aggregation type of many-to-many relationship
        self.employees = []
        
        