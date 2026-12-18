import re

text = input("Enter paragraph: ")
password = input("Enter password: ")

words = text.split()

print("\nWord Count:", len(words))
print("Sentence Count:", len(re.findall(r'[.!?]+', text)))

print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Spaces:", sum(c.isspace() for c in text))
print("Special Characters:",
      sum(not c.isalnum() and not c.isspace() for c in text))

print("\nPalindrome Words:")

for word in words:
    if len(word) > 1 and word.lower() == word.lower()[::-1]:
        print(word)

print("\nReversed Words:")

for word in words:
    print(word[::-1])

print("\nMasked Preview:", text[:3] + "*" * max(0, len(text)-3))

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]

print("\nPassword Security:")

for i, rule in enumerate(rules, 1):
    print("Rule", i, ":", "Pass" if rule else "Fail")

print("Password Strength:", sum(rules), "/5")
