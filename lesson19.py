class Employee:
    def __init__(self,name):
        self.name = name
        self.role = "guest"
        self.action = True
        
    def promotion(self):
        print(f"promoting {self.name}")
        self.role = "admin"
        
    def fire(self):
        print(f"Firing {self.name}")
        self.role = "none"
        self.action = False
        
        
    def show_badge(self):
        print(f" name: {self.name}, role= {self.role}, action={self.action}")
        
        
    def demote(self):
        print(f"demoting {self.name}")
        self.role = "guest"
        
    
    
emp1 = Employee("Alice")
emp2 = Employee("Bob")

print("-----DAY 1------")
emp1.show_badge()
emp2.show_badge()

emp1.promotion()

emp2.fire()

print("-----Day 100-----")
emp1.show_badge()
emp2.show_badge()

print("---- day 102-----")
emp1.demote()
print(f"now {emp1.name} is {emp1.role}")