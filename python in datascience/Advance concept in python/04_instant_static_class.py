class Employee:
    company = "HP"
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def print_info(self):
        info = f"Name: {self.name} salary: {self.salary} company: {Employee.company}    "
        print(info)

e1 = Employee("jack doe", 34555)
e2 = Employee("johan ",34555)
# print(Employee.company)
# print(Employee.name)
e1.print_info()
e2.print_info()