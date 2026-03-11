import requests

url = "http://127.0.0.1:8000/add_album"

data = {
    "Title" : "TaylorSwift"
    "ArtistId" : 333
}

response = requests.post(url, params=data)

print(response.json())