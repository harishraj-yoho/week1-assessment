import csv
with open("employee.csv","r") as file:
    reader = csv.DictReader(file)
    employees = list(reader)
for emp in employees:
    emp["salary"] = int(emp["salary"])

##
def bonus(salary, rate=0.1,*extras,**options):
    total = salary*rate+sum(extras)

    if "cap" in options:
        total = min(total,options["cap"])
    return total
print("Bonus:",bonus(50000,0.1,1000,2000,cap=7000))
##
class Employee:
    def __init__(self,name,salary):
        if salary<0:
            raise InvalidSalaryError(f"Invalid salary:{salary}")
        self.name = name
        self.salary = salary
    def annual_salary(self):
        return self.salary * 12
    def get_details(self):
        return f"Name:{self.name},Salary:{self.salary}"

class Manager(Employee):
    def __init__(self, name, salary,team_size):
        super().__init__(name, salary)
        self.team_size = team_size
    def get_details(self):
        return super().get_details() + f", Team Size:{self.team_size}"

class InvalidSalaryError(Exception):
    pass

emp1 = Employee("Arun",30000)
print(emp1.get_details())
print("Annual Salary:",emp1.annual_salary())

mgr = Manager("Priya",45000,5)
print(mgr.get_details())
##
above_50000 = [
    emp["name"] for emp in employees if emp["salary"] > 50000
]
print("\nEmployees Salary Above 50000:",above_50000)

##
raised_salaries = list(map(
    lambda emp:(emp["name"],emp["salary"] * 1.10),employees
))
print("10% Salary raise:",raised_salaries)

##
chennai_employees = list(filter(
    lambda emp: emp["city"]=="Chennai",employees
))
print("Employees from chennai:",[emp["name"] for emp in chennai_employees])

##
print("\nLoop Results:")
for emp in employees:
    if emp["salary"]==0:
        continue
    if emp["salary"] > 85000:
        print("Stopped at:",emp["name"])
        break
    print(emp["name"],emp["salary"])

##
try:
    Invalid_emp = Employee("Test",-500)
except InvalidSalaryError as e:
    print("\nError:",e)
finally:
    print("Transaction finished")