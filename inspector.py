import subprocess
import datetime
import sys

if len(sys.argv[1]) < 3:
    print("you don't write site name")
    sys.exit(1)

ip=sys.argv[1]
time=datetime.datetime.now()
exact_time = time.strftime("%Y-%m-%d   %H-%M-%S")
cmd=["ping","-c","1",ip]

percent=subprocess.run(cmd,capture_output=True,text=True)

if "0% packet loss" in percent.stdout:
    status = "UP"
else:
    status = "Down"
log_message=f"[{exact_time}] CHECK: {ip} is {status}\n"

with open("inspector.log","a") as log_file:
    log_file.write(log_message)
    
print(f"logged: {log_message}")