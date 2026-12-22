import sys

import bs4
import requests

# printing the text..
link = input("Enter the url: ").strip()
if not link.startswith(("http://", "https://")):
    link = "https://" + link

try:
    page = requests.get(link, timeout=15)
    page.raise_for_status()
except requests.exceptions.RequestException as error:
    sys.exit(f"Could not download the page: {error}")

print(page.text)

# print the text in a readable form..
soup = bs4.BeautifulSoup(page.text, 'html.parser')
text_format = soup.prettify()
print(text_format)

# print the list of image tag....
image_list = soup.find_all('img')
print(image_list)

# print the no of image tag.....
count_the_image = len(image_list)
print("Number of images:", count_the_image)
