from datetime import datetime,timedelta

print(datetime.now())
now=datetime.now()
print("formatted:",now.strftime("%d/%m/%Y %H:%M:%S"))

next_week=now+timedelta(days=7)
print(next_week)