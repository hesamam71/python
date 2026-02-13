import subprocess

cmd_result = subprocess.run(["ls", "-l"],capture_output=True,text=True)

output_text = cmd_result.stdout

print("python capture this file...")
print(output_text)
if "lesson8.py" in output_text:
    print("we have found lesson8")
else:
    print("there is no lesson8 here!")