# String 
# Sequence of Characters
# Used:  
#   - Text Processing 
#   - Pattern Matching 
#   - Parsing 
#   - Frequency Counting

def count_vowels(text): # Time O(n), Space O(1)
    count = 0 
    for char in text.lower():
        if char in ['a', 'i', 'e', 'o', 'u']:
            count += 1
    return count

def reverse_string(text): # Time O(n^2), Space O(n)
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text

    # return text[::-1] # Time/Space O(n)

def is_palindrome(text): # Time/Space O(n)
    return text == reverse_string(text)

def print_formatted(number):
    # your code goes here
    for i in range(1, number + 1):
        width = len(f"{number:b}")
        print(f"{i:{width}} {i:{width}o} {i:{width}X} {i:{width}b}")

def print_full_name(first, last):
    print(f"Hello {first.capitalize()} {last.capitalize()}! You just delved into python.")

if __name__ == '__main__':
    # String Foramtring
    n = int(input())
    print_formatted(n)

    # String Validators
    s = "Yousef"
    print(True in list(map(lambda n:n.isalnum(), s)))
    print(True in list(map(lambda n:n.isalpha(), s)))
    print(True in list(map(lambda n:n.isdigit(), s)))
    print(True in list(map(lambda n:n.islower(), s)))
    print(True in list(map(lambda n:n.isupper(), s)))

    # Full Name
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    print_full_name(first_name, last_name)
    
    