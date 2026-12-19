from urllib.request import urlopen, Request

url = 'https://www.wikipedia.org/'

headers = {'User-Agent': 'Mozilla/5.0'}


request = Request(url, headers=headers)
response = urlopen(request)
html = response.read()

print(html)