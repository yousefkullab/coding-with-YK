# Understand 
# Input string of 'a', 'b'
# Output return True if all a's appear before b's else False

# Example 
# s = "aaabbb"
# True

# Use loop with bool variable
# code
def checkString(s: str) -> bool:
    seen_b = False
    for char in s:
        if char == 'b':
            seen_b = True
        elif char == 'a' and seen_b:
            return False
    return True

s = "aaabbb"
print(checkString(s))

# Complexity Time O(n), Space O(1)

