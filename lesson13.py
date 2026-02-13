import json
print("---reading configuration---")
with open ("db_config.json","r") as myfile:
    config = json.load(myfile)
print(f"connecting to host {config['database_host']}")
print(f"port: {config['port']}")

if config["debug_mode"]:
    print("Warining : debug mode is on")
#else:
 #   print("Ops!, nothing happen!")