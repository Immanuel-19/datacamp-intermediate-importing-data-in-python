import pandas as pd
import requests
import zipfile
from io import BytesIO
from urllib.request import urlretrieve

zip_url = 'https://archive.ics.uci.edu/static/public/186/wine+quality.zip'

response = requests.get(zip_url)

with zipfile.ZipFile(BytesIO(response.content)) as z:

    print(z.namelist())

    with z.open('winequality-red.csv') as file:
        df = pd.read_csv(file, sep=';')

print(df.head())