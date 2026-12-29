from employee.details import employee_details
from employee.salary import calculate_salary

employee_details()

total_salary = calculate_salary(50000, 5000)

print("Total Salary:", total_salary)