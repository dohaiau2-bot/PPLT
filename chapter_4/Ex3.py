class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name

    def calculate_salary(self):
        return "Undefined"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, base_salary):
        super().__init__(emp_id, name)
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, work_hours, hourly_rate):
        super().__init__(emp_id, name)
        self.work_hours = work_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.work_hours * self.hourly_rate

# Demonstrating Polymorphism
employees = [
    FullTimeEmployee(101, "Alice", 5000),
    PartTimeEmployee(102, "Bob", 80, 25),
    FullTimeEmployee(103, "Charlie", 6000)
]

print("--- Employee Payroll ---")
for emp in employees:
    print(f"Name: {emp.name} | Salary: ${emp.calculate_salary()}")