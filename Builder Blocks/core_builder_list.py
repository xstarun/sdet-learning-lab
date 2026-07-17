# =====================================
# LIST
# =====================================

# Definition:
# Ordered, mutable collection of items.

# Why:
# Store multiple values in one variable.

# Can store:
# Numbers, strings, dictionaries, lists, etc.

# ETL Uses:
# Customer IDs
# Failed records
# File names
# Query results



cities = []
cities.append("Delhi")
print(cities)

# Common Methods:
# append() -> Add one object
# extend() -> Add all elements from another collection
# remove() -> Remove by value
# pop() -> Remove by index
# len() -> Number of items
# max() -> Largest value
# min() -> Smallest value
 
cities.append("Mumbai")
cities.extend(["Bangalore","Pune"])
print(cities)