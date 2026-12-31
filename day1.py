print("Hello GSoC 2027!")
print("My open-source journey starts today.")
print("I am Anchal Singh.")
name = input("enter your name:")
year = int(input("enter your graduation year:"))
daily_hours = float(input("enter hours:"))
days_per_week = int(input("enter the days per week:"))
weekly_hours = daily_hours * days_per_week
jan_hours = weekly_hours * 4.4
meets_target = weekly_hours >= 18
print(name)
print(f"daily hours = {daily_hours}")
print(f"weekly hours = {weekly_hours}")
print(f"jan hours = {jan_hours}")
print(meets_target)


