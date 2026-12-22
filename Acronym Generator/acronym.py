import re

user_input = input("Enter your sentence: ")

# Split on anything that isn't a letter or digit, so punctuation and hyphens are ignored:
# "Portable Network Graphics!" -> PNG, "state-of-the-art" -> SOTA
words = re.findall(r"[^\W_]+", user_input)

acronym = ""

for word in words:
    acronym += word[0].upper()

if acronym:
    print(acronym)
else:
    print("Please enter a sentence that contains at least one word.")
