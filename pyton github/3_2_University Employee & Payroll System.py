
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, *args, hourly_rate, hours_worked):
        super().__init__(*args)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, *args, stipend, attendance_factor):
        super().__init__(*args)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


employees = [
    FullTimeEmployee("E01", "Aarav", "IT", 30000,
                     hra=6000, da=3000, bonus=2000),

    PartTimeEmployee("E02", "Diya", "Support", 0,
                     hourly_rate=300, hours_worked=60),

    Intern("E03", "Kabir", "IT", 0,
           stipend=12000, attendance_factor=0.9)
]

total = 0

print("\nMONTHLY PAYROLL REPORT")

for emp in employees:
    emp.display_info()
    total += emp.calculate_salary()

print("Total Expenditure:", total)
