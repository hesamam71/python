import sys
import subprocess


if len(sys.argv[1]) < 2:
    print("you dont enter right domain")
    sys.exit(1)
ip=sys.argv[1]

cmd = ["ping","-c","1",ip]
up=subprocess.run(cmd,capture_output=True,text=True)
if "0% packet loss" in up.stdout:
    print (f"site {ip} is up")
else:
    print (f"site {ip} is down")