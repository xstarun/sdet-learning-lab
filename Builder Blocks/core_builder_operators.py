# ==========================================
# Builder Block 3 - Operators
# ==========================================

# Operators are symbols that perform operations
# on values or variables.
#
# Real ETL Example:
# Compare source and target row counts,
# calculate missing records, validate conditions.

a = 15
b = 4

# ------------------------------------------
# Arithmetic Operators
# Used for mathematical calculations
# ------------------------------------------

# Addition (+)
# Adds two values.
print("Addition:", a + b)

# Subtraction (-)
# Finds the difference between two values.
# ETL Use Case:
# Calculate missing records.
print("Subtraction:", a - b)

# Multiplication (*)
# Multiplies two values.
print("Multiplication:", a * b)

# Division (/)
# Returns the result as a float.
print("Division:", a / b)

# Floor Division (//)
# Returns only the quotient.
# Example:
# 15 // 4 = 3
print("Floor Division:", a // b)

# Modulus (%)
# Returns the remainder.
# Example:
# 15 % 4 = 3
# ETL Use Case:
# Find remaining records after batch processing.
print("Modulus:", a % b)

# Power (**)
# Raises a number to a given power.
# Example:
# 2 ** 5 = 32
print("Power:", a ** b)