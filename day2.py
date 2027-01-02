weekly_hours = float(input("enter weekly hours:"))
days_missed = int(input("enter no. of days missed per week:"))
commits_done = int(input("enter no of commits done:"))
if weekly_hours >= 18 and days_missed == 0 and commits_done>=5:
	print("Top-tier week! Keep this GSoC pace.")
elif weekly_hours >= 18:
	print("Hours achieved, ab consistency aur commits badhao.")
elif weekly_hours >= 10 or commits_done >= 3:
	print("Decent progress, agle hafte 18+ hrs aur 5+ commits target karo.")
else:
	print("Warning: Is hafte ka plan reset karne ki zaroorat hai.")
