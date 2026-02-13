import urllib.request
websites = [
    "https://www.google.com", 
    "https://www.github.com", 
    "https://this-site-does-not-exist.com"
]

print("---checking websites---")

for s in websites:
    try:
        code=urllib.request.urlopen(s).getcode()
        if code==200:
            print(f"web site {s} is up and running")
    except Exception as e:
        print(f"{s} is OFFLINE ERROR {e}")
print ("---check is complete!---")