import datetime

time=datetime.datetime.now()

print(f"Raw time {time}")


clear_time = time.strftime("%Y-%m-%d   %H-%M-%S")
print(f"Time stamp is {clear_time}")
