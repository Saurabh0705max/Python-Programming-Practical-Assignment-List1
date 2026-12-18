class Employee:

    def __init__(self, emp_id, name, department, salary):

        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def calculate_salary(self):
        return self.salary

    def display_info(self):
        print(self.emp_id, self.name, self.department)


class FullTimeEmployee(Employee):

    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):

    def __init__(self, *args, hourly_rate, hours):
        super().__init__(*args)

        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


class Intern(Employee):

    def __init__(self, *args, stipend, attendance):
        super().__init__(*args)

        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance


employees = [

    FullTimeEmployee(1, "Rahul", "IT", 30000,
                     hra=5000, da=3000, bonus=2000),

    PartTimeEmployee(2, "Aman", "HR", 0,
                     hourly_rate=200, hours=50),

    Intern(3, "Neha", "AI", 0,
           stipend=10000, attendance=0.9)
]

total = 0

for emp in employees:

    emp.display_info()

    salary = emp.calculate_salary()

    print("Salary:", salary)

    total += salary

print("\nTotal Payroll:", total)
