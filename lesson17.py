class Servers:
    def __init__(self,name,ip,os):
        self.name = name
        self.ip = ip
        self.os = os
        
    def ping(self):
        print(f"Pinging {self.name} {self.ip} ... successfully!")

s1 = Servers("web-server","10.0.0.1","Ubuntu")
s2 = Servers("data-base", "10.0.0.2", "Windows")

print(f"Server 1 is {s1.name}")
s1.ping()

print(f"server 2 is {s2.name}")
s2.ping()