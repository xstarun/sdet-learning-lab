# ============================================
# Builder Block 4 - Strings
# ============================================

# Creating Strings
name = "Tarun"
company = "W Energy"

print(name)
print(company)

# Indexing
text = "Python"
print(text[0])     # P
print(text[-1])    # n

# Slicing
print(text[0:3])   # Pyt
print(text[:4])    # Pyth
print(text[2:])    # thon
print(text[::-1])  # nohtyP

# Length
print(len(text))

# Concatenation
first = "Data"
second = "QA"
print(first + " " + second)

# Membership
sentence = "Python Programming"
print("Python" in sentence)
print("Java" in sentence)

# Immutability
text = "Hello"
# text[0] = "Y"    # Uncomment to see TypeError

text = "Y" + text[1:]
print(text)

# ============================================
# String Methods
# ============================================

text = "python"
print(text.upper())

text = "PYTHON"
print(text.lower())

text = "  ETL Testing  "
print(text.strip())

text = "ETL Testing"
print(text.replace("Testing", "QA"))

text = "John,David,Alice"
print(text.split(","))

text = "Python Programming"
print(text.startswith("Py"))
print(text.endswith("ing"))

text = "Python"
print(text.find("t"))
print(text.find("z"))