import os
from xdk import Client

client = Client(bearer_token=os.environ["X_BEARER_TOKEN"])
user = client.users.get_by_username("immanuelahanonu")
print(user.data)
