class Employ:
    company = "Asus"
    def __init__(self,salary,name,bond,company):
        self.salary = salary
        self.name = name
        self.bond=bond
        self.company = company
    def get_salary(self):
         print(self.salary)

    def emp_details(self):
        print(f"The name of the employ{self.name} The working life of employ is {self.bond} the salary of the employ is{self.salary}")

e1 = Employ(14000,"sudhasu",45,"Tesla")   
print(e1.company)
print(Employ.company)
print(dir(e1 ))