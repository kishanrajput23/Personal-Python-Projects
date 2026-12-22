import sys

import language_tool_python

text = input("Enter your text: ")

# Uses the free public LanguageTool API, so no Java or large download is needed (internet required).
try:
    tool = language_tool_python.LanguageToolPublicAPI("en-US")
    try:
        corrected_text = tool.correct(text)
    finally:
        tool.close()
except Exception as error:
    sys.exit(f"Grammar check failed: {error}\nThe free API allows about 20 requests per minute; "
             "wait a minute and try again, and check your internet connection.")

print(corrected_text)
