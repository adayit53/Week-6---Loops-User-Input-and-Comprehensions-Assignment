import re

# Employee Information
employees = []

# Employee ID
def verify_employee_id(emp_id):
   return emp_id.isdigit() and len(emp_id) <= 7

# Employee Name
def verify_name(name) :
    format = r"^[A-Za-z\s'\-]+$"
    return re.match(format, name)

# Employee Email Address
def verify_email(email) :
    format = r"^[A-Za-z0-8._%+-]+@[A-Za-z0-8.-]+\.[A-Za-z]{2,}$"
    return re.match(format, email)

# Employee Address
def verify_address(address) :
    bad_characters = r"[!\"@\$%\^&\*\=\+\<>;\?:\[\]\{\}]"
    return not re.search(bad_characters, address)

# Employee Salary
def verify_salary(salary) :
    try:
        salary = float(salary)
        return 18 <= salary <= 27
    except ValueError:
        return False
    

# Employee ID
while True:
    emp_id = input ("Please Enter Employee ID ( Less than 7 Digits)")
    if verify_employee_id(emp_id):
        break
    else: 
        print("Please Try Again! Invalid Employee ID.")

# Employee Name
while True:
    emp_name = input("Please Enter Employee Name:")
    if verify_name(emp_name):
        break
    else:
        print("Please Try Again! Invalid Employee's Name")

# Employee Email
while True:
    emp_email = input("Please Enter Employee's Email Address:")
    if verify_email(emp_email):
        break
    else: 
        print("Please Try Again! Invalid Email Adress")

# Employee Salary
while True:
    emp_salary = input("Enter Employee Salary (Range 18-27):")
    if verify_salary(emp_salary):
        emp_salary = float(emp_salary)
        break
    else: 
        print ("Please Enter a Number Between 18 and 27! Invalid Salary")

# Employee Address
while True:
    emp_address = input("Please Eneter Employee Address:")
    if emp_address == "":
        break
    elif verify_address(emp_address):
        break
    else: 
        print("Please Try Again! Invalid Address.")

# Employees Data Dictionary
employee = {
    "Employee ID" : emp_id,
    "Employee Name" : emp_name,
    "Employee Email" : emp_email,
    "Employee Address" : emp_address,
    "Employee Salary" : emp_salary
}
employees.append(employee)

# Is there additional information to input?
while True:
    again = input("Is there another employee information to ener? (YES or NO):").upper()
    if again !="YES":
        break


# Employee Data Updates
updated_employees = [
    {
       "Employee ID": emp["Employee ID"],
        "Employee Name": emp["Employee Name"] + " IT Department",
        "Employee Email": emp["Employee Email"],
        "Employee Address": emp["Employee Address"],
        "Employee Salary": round(emp["Employee Salary"] * 1.30, 2) 
    }
    for emp in employees
]

# Employee List
print("Updated Employee Information")
for emp in updated_employees:
    print(emp)
