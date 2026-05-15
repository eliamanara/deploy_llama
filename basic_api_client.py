import requests

url = "<URL_HERE>"

headers = {"Authorization": "<BASIC_AUTH_TOKEN_HERE>"}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    print("Response:", response.text)
else:
    print(f"Request failed with status code {response.status_code}.")
