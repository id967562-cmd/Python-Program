import requests
r = requests.get('https://api.github.com/users/sagar')
print(r.text)
with open("Sagar.txt","w") as f:
          f.write(r.text)


import requests

url = "https://jsonplaceholder.typicode.com/posts"

student = {
    "name": "Sagar",
    "age": 21,
    "course": "BCA"
}

response = requests.post(url, json=student)

print(response.status_code)
print(response.json())


import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=10
    )

    response.raise_for_status()

    print(response.json())

except requests.exceptions.RequestException as e:
    print("Error:", e)