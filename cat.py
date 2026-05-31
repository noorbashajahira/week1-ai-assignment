import requests

url = "https://catfact.ninja/fact"

requests = requests.get(url)

data = requests.json()

print("=== Cat Fact ===")
print(data["fact"])
