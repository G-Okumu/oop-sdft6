from employee_management import Employee

class CLI:
    
    def add_employees(self):
        print("=========Creating an employee=========")
        id = input("Enter id: ")
        first_name = input("Enter Employee first name: ")
        second_name = input("Enter Employee second name: ")
        
        # instantiate the Employee
        new_employee = Employee(id, first_name, second_name )
        
        print(f'EMployee {new_employee.first_name} created')
        
        print("All employees created: ")
        for employee in Employee.employees:
            print(f"{employee.first_name}, {employee.last_name}")
    
    
    
    def start(self):
        while True:
            print("\nMenu:")
            print("1. Add Employee")
            print("2. Add Employee Details")
            print("3. Add Project")
            
            choice = input("Enter you choice")
            
            if(choice == '1'):
                self.add_employees()
            elif(choice == '2' ):
                 print("choice one selected, adding employee details")
            elif(choice == '3'):
                 print("choice one selected, creating a project")
            else:
                print("invalid choice")


if __name__ == "__main__":
    cli = CLI()
    cli.start()