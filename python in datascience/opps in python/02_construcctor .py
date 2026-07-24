class Employ:
    def __init__(self,salary,name,bond):
        self.salary = salary
        self.name = name
        self.bond=bond
    def get_salary(self):
         print(self.salary)

    def emp_details(self):
        print(f"The name of the employ{self.name} The working life of employ is {self.bond} the salary of the employ is{self.salary}")

        








e = Employ(34000,"sudhansu",5)
print(e.get_salary())
e.emp_details()