import requests

target_url = "http://www.google.com/fake-page"

print(f"connecting to {target_url}")

response = requests.get(target_url)

print(f"status code is :{response.status_code}")

if response.status_code == 200:
    print ("everything is fine")
else:
    print ("there is a problem")