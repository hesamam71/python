import requests

websites = [
    "https://google.com", 
    "https://github.com",
    "https://this-site-does-not-exist.com"
]

print("--- let's check the websites---")
for s in websites:
    try:
        respond=requests.get(s,timeout=3)
        if respond.status_code==200:
            print(f"{s} is UP!")
        else:
            print(f"{s} returned {respond} code!!")
    except Exception as e:
        print(f"{s} is DOWN!")