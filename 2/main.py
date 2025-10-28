from typing import List
from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name, e_id) -> None:
        self.name = name
        self.e_id = e_id

    @abstractmethod
    def calculate_salary(self) -> float:
        pass

    def __str__(self):
        return f"Employee {self.name}, ID: {self.e_id}"


class FullTimeEmployee(Employee):
    def __init__(self, name, e_id, monthly_salary):
        super().__init__(name, e_id)
        self.monthly_salary: float = monthly_salary
    def calculate_salary(self):
        return self.monthly_salary

class PartTimeEmployee(Employee):
    def __init__(self, name, e_id, hours_worked, hourly_rate) -> None:
        super().__init__(name, e_id)
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate 
    
    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate


class Freelancer(Employee):
    def __init__(self, name, e_id, project_count, payment_per_project) -> None:
        super().__init__(name, e_id)
        self.project_count = project_count
        self.payment_per_project = payment_per_project

    def calculate_salary(self):
        return self.project_count * self.payment_per_project

class PayrollSystem:
    def __init__(self) -> None:
        self.employees : List[Employee] = []
    
    def add_employee(self, employee: Employee):
        self.employees.append(employee)
    
    def generate_payroll(self):
        total_payroll = 0
        for emp in self.employees:
            salary = emp.calculate_salary()
            print(f"{emp} --> salary: {salary}")
            total_payroll += salary 
        print(f"total company payroll : ---> {total_payroll}")


if __name__ == "__main__":
    fte = FullTimeEmployee("Reesav", "1", 8080808)
    pte = PartTimeEmployee("Aman", "2", 80, 30)
    fl = Freelancer("Albin", "2", 5, 100000)

    payroll = PayrollSystem()
    payroll.add_employee(fte)
    payroll.add_employee(pte)
    payroll.add_employee(fl)

    payroll.generate_payroll()