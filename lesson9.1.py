import subprocess
print("we are pinging google.com .....")
cmd = ["ping", "-c", "1", "google.com"]
percent = subprocess.run(cmd,capture_output=True,text=True)
if "0% packet loss" in percent.stdout:
    print("no packet loss")
else:
    print("unfortunetly there is packet loss")