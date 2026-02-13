class User:
    def __init__(self, username):
        self.username = username
        self.is_secure = False
        
    def audit_password (self, password):
        if len(password) < 8:
            print(f"{self.username}: Password is too short")
            return
        
        has_number = any(char.isdigit() for char in password)
        
        if not has_number:
            print(f"{self.username}: No number found in password")
        else:
            print(f"{self.username}: password accepted")
            self.is_secure = True
            
users = [User("admin"),User("guest"),User("bob")]
password = ["Supersecret1","123","Password213412"]

print("---Security audit---")

for user, pwd in zip(users,password):
    user.audit_password(pwd)