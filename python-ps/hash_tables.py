# Hash Tables (Dictionary / Hash Map)
# Note: A set is also hash-table based and is excellent for existence/duplicate checking.
# Hash Tables is tow kinds Map (key value) paris and Set (no repeated values)

# Dictionary ( key, value )
# Insert/Search/Delete avarage O(1) , worst case O(n)
# Used:
#   - Frequency Counting
#   - Fast Lookup
#   - Duplicate Detection
#   - Grouping Data

# Hash Set ( Unique Elements ) 
# Add/Search/Delete avarage O(1)
# Used: 
#   - Remove duplicates

users = {
    "yousef": 24,
    "Ali": 22,
    "mina": 20
}

# Access / Lookup ( Complexity Avg O(1) )
age = users["yousef"] # users.get("yousef") if not found return None
print(age)

# Insert ( Complexity Avg O(1) )
users["omar"] = 23 # Note if the key is exist the value will updated
print(users)

# Delete ( Complexity Avg O(1) )
del users["Ali"] # you can also use pop()
print(users)

# Search  Complexity Avg O(1))
if "yousef" in users:
    print("Found")
