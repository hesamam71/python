import json
raw_data= '{"instance_id":"i-12345", "status":"running", "tags": ["web","prod"]}'
print(f"type before: {type(raw_data)}")
server_config = json.loads(raw_data)

print(f"type after : {type(server_config)}")

print(f"Server ID: {server_config['instance_id']}")
print(f"server Tag: {server_config['tags'][0]}")