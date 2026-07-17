# ============================================
# Builder Block 6 - Dictionary
# ============================================

# Creating a Dictionary
employee = {
    "id": 101,
    "name": "Tarun",
    "city": "Noida"
}

print(employee)

# Accessing Values
print(employee["id"])
print(employee["name"])
print(employee["city"])

# Using get() (Safe Access)
print(employee.get("name"))
print(employee.get("salary"))      # Returns None

# Adding a New Key
employee["department"] = "QA"
print(employee)

# Updating an Existing Key
employee["city"] = "Gurugram"
print(employee)

# Dictionary Methods

# Keys
print(employee.keys())

# Values
print(employee.values())

# Key-Value Pairs
print(employee.items())

# Membership Check
print("name" in employee)
print("salary" in employee)

# Length
print(len(employee))

# ============================================
# ETL / API Example
# ============================================

api_response = {
    "employee_id": 1001,
    "employee_name": "Rahul",
    "status": "Active",
    "salary": 85000
}

print(api_response["employee_name"])
print(api_response.get("status"))
print(api_response.get("department"))   # None

# Validate Status

if api_response.get("status") == "Active":
    print("Employee is Active")
else:
    print("Employee is Inactive")