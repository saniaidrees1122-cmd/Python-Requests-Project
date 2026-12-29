
import requests

url = "https://api.github.com/users/python"
response = requests.get(url, timeout=10)

print(response.status_code)  # 200 = OK

data = response.json()  # JSON to dictionary

print(data["name"])
print("Public repos:", data["public_repos"])
