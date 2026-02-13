import subprocess
print("we are trying to run linux command uptime...")

subprocess.run(["ls","-l"], check=True)

print("check complete")