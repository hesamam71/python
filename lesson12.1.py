import json
user_input = '{"username":"admin", "is_active":true,"roles":["read","write"]}'
print(f"before convert: {type(user_input)}")
convert_user = json.loads(user_input)
print(f"after convert: {type(convert_user)}")
if convert_user["is_active"]==False:
    print(f"user {convert_user['username']} is suspend")
else:
    print(f" user {convert_user['username']} is active")