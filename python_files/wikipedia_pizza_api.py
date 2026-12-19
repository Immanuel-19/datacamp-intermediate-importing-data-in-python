import requests

url = 'https://en.wikipedia.org/w/api.php?action=query&prop=extracts&format=json&exintro=&titles=pizza'

headers = {
    "User-Agent": "Checking out the Wikipedia API for pizza information"
}

r = requests.get(url, headers=headers)

print(r.json())
