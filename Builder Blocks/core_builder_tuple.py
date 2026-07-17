# ===================================
# TUPLE
# ===================================
# Definition:  Ordered, immutable collection.
# Why: Used when data should not change.
# ETL Uses: Fixed schema Constant configuration Database column names Coordinates
# Key Difference:  List -> Mutable  Tuple -> Immutable

months = (
    "Jan",
    "Feb",
    "Mar"
)

print(months)


location = (
    28.6139,
    77.2090
)

print(location)

months = (
    "Jan",
    "Feb",
    "Mar",
    "April"
)

print(months)
