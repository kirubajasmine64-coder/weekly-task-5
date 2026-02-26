
class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary
class Manager(Employee):
    def calculate_salary(self):
        return self.base_salary + 10000   
class Developer(Employee):
    def calculate_salary(self):
        return self.base_salary + 5000  
class Intern(Employee):
    def calculate_salary(self):
        return self.base_salary - 2000  
m = Manager("kirubas", 50000)
d = Developer("malu", 40000)
i = Intern("anas", 20000)
print(m.name, "Salary:", m.calculate_salary())
print(d.name, "Salary:", d.calculate_salary())
print(i.name, "Salary:", i.calculate_salary())