from datetime import datetime
t_in, t_out = datetime.strptime("22:00", "%H:%M"), datetime.strptime("06:00", "%H:%M")
print("Night shift 22:00 -> 06:00, naive hours:", (t_out - t_in).total_seconds() / 3600)

week1, week2 = 55.0, 25.0
print(f"Dev Patel: week 1 = {week1} h, week 2 = {week2} h, period = {week1 + week2} h")
print("Overtime if you count the 2-week period vs 80 h:", max(0, week1 + week2 - 80), "h")
print("Overtime if you count each week vs 40 h:      ", max(0, week1 - 40) + max(0, week2 - 40), "h")
