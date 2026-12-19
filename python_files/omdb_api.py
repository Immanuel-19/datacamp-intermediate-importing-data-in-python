import requests

url = 'http://www.omdbapi.com/?t=hackers&apikey=c54e3611'

r = requests.get(url)

json_data = r.json()

for key, value in json_data.items():
    print(f"{key}: {value}")


