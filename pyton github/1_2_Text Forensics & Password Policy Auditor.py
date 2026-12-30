
import re

text = input("Enter paragraph: ")
password = input("Enter password: ")

words = re.findall(r"\b[\w']+\b", text)
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]

print("\nTEXT REPORT")
print("Words:", len(words))
print("Sentences:", len(sentences))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special Symbols:", sum(not c.isalnum() and not c.isspace() for c in text))
print("Spaces:", sum(c.isspace() for c in text))

palindrome = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
print("Palindrome words:", palindrome)
print("Reversed words:", [w[::-1] for w in words])

masked = re.sub(
    r"([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+)",
    r"\1***\2", text
)
masked = re.sub(r"\b(\d{2})\d+(\d{2})\b", r"\1******\2", masked)
print("Masked preview:", masked)

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]

labels = ["Length >= 10", "Mixed Case", "Contains Digit",
          "Contains Symbol", "No Spaces"]

print("\nPASSWORD REPORT")
for label, result in zip(labels, rules):
    print(label, "PASS" if result else "FAIL")

print("Strength Score:", sum(rules), "/ 5")
