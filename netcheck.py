import urllib.request

site="https://www.herts.ac.uk"

print(f"we are checking {site}...")
try:
    code = urllib.request.urlopen(site).getcode()
    if code == 200:
        print(f"Site {site} is ONLINE!")
        
    else:
        print(f"site {site} return code: ",code)
except:
    print("Site is offline")