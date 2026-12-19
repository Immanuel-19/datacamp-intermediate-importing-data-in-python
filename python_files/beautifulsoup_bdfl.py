from bs4 import BeautifulSoup
import requests

url = 'https://www.python.org/~guido/'

r = requests.get(url)

html_doc = r.text

soup = BeautifulSoup(html_doc, 'html.parser')

pretty_soup = soup.prettify()

print(pretty_soup)

print(soup.title)
print("---------------------------------")
print(soup.text)