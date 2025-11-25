import sys

if len(sys.argv) == 2:
    script_name = sys.argv[0]
    s = sys.argv[1]
    print("User provided string:")
else:
    script_name = sys.argv[0]
    s = "madam"
    print("No input given - using default string:")

original = s.lower()
reverse = ""

for ch in original:
    reverse = ch + reverse

if original == reverse:
    result = "palindrome"
else:
    result = "not a palindrome"

print("Script name:", script_name)
print("String:", s)
print("Reversed string:", reverse)
print("Result:", result)