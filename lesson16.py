import requests

print ("-- getting info --")
url = "https://api.github.com/users/hesamam71"
response = requests.get(url)

if response.status_code == 200 :
    users = response.json()
    
    name = users.get("name") or "Anonymous"
    location = users.get("location") or "no location"
    bio = users.get("bio") or "no bio"
    print(f"username is: {users['login']}")
    print(f" name: {name}")
    print(f" location: {location}")
    print(f" bio : {bio}")
else:
    print ("Error fetching data")