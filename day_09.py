###GET
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

print(response.status_code)

users = response.json()

for user in users:
    print(user["name"])

###Query Parameters
import requests

url = "https://jsonplaceholder.typicode.com/posts"

params = {"userId": 1}

response = requests.get(url, params=params)

print(response.json())

###Post
import requests

url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "Python",
    "body": "Learning API",
    "userId": 1
}

response = requests.post(url, json=data)

print(response.status_code)
print(response.json())

###API Error Handling
import requests

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    print(response.json())

except requests.exceptions.RequestException as error:
    print("Error:", error)
    
