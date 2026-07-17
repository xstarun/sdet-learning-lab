# ============================================
# Builder Block 5 - Sets
# ============================================

# Creating a Set
numbers = {10, 20, 30, 40}
print(numbers)

# Duplicate Removal
duplicates = {10, 20, 20, 30, 30, 40}
print(duplicates)

# Length
print(len(duplicates))

# Add Element
numbers.add(50)
print(numbers)

# Remove Element
numbers.remove(20)
print(numbers)

# Discard Element (No Error if Value Doesn't Exist)
numbers.discard(100)
print(numbers)

# Pop Element (Removes Any One Element)
removed = numbers.pop()
print("Removed:", removed)
print(numbers)

# Membership Check
print(30 in numbers)
print(100 in numbers)

# ============================================
# Set Operations
# ============================================

source = {101, 102, 103, 104}
target = {101, 102, 103, 105}

# Difference (Present in Source but Missing in Target)
print(source - target)

# Difference (Present in Target but Missing in Source)
print(target - source)

# Intersection (Common Records)
print(source & target)

# Union (All Unique Records)
print(source | target)

# Equality Check
print(source == target)

# ============================================
# ETL Example
# ============================================

source_ids = {1001, 1002, 1003, 1004}
target_ids = {1001, 1002, 1004}

missing_records = source_ids - target_ids
extra_records = target_ids - source_ids
common_records = source_ids & target_ids

print("Missing Records :", missing_records)
print("Extra Records   :", extra_records)
print("Common Records  :", common_records)