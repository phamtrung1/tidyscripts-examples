"""Writes one schedule (weekdays at 07:30) for all three schedulers."""
import plistlib
from pathlib import Path

WIN = r"C:\tidy"                            # example install folders
MAC = "/Users/you/tidy"
LABEL = "com.tidyscripts.dailyreport"
out = Path(__file__).resolve().parent / "schedules"
out.mkdir(exist_ok=True)

# Windows Task Scheduler (run in cmd.exe; ^ continues the line)
win = "\n".join([
    'schtasks /Create /TN "Tidy\\DailyReport" ^',
    "  /SC WEEKLY /D MON,TUE,WED,THU,FRI /ST 07:30 ^",
    f'  /TR "\\"{WIN}\\.venv\\Scripts\\python.exe\\" '
    f'\\"{WIN}\\daily_report.py\\""',
])
(out / "windows_task.cmd").write_text(win + "\n")

# cron (paste into: crontab -e)
cron = (f"30 7 * * 1-5 cd {MAC} && .venv/bin/python daily_report.py"
        " >> logs/cron.log 2>&1")
(out / "crontab.txt").write_text(cron + "\n")

# launchd (save to ~/Library/LaunchAgents/)
job = {
    "Label": LABEL,
    "ProgramArguments": [f"{MAC}/.venv/bin/python",
                         f"{MAC}/daily_report.py"],
    "WorkingDirectory": MAC,
    "StartCalendarInterval": [{"Weekday": d, "Hour": 7, "Minute": 30}
                              for d in range(1, 6)],  # 1 = Monday
    "StandardOutPath": f"{MAC}/logs/launchd.out.log",
    "StandardErrorPath": f"{MAC}/logs/launchd.err.log",
}
plist = out / f"{LABEL}.plist"
plist.write_bytes(plistlib.dumps(job))
check = plistlib.loads(plist.read_bytes())

print("[Windows] schedules/windows_task.cmd")
print(win)
print("\n[cron] schedules/crontab.txt")
print(cron)
print(f"\n[launchd] schedules/{plist.name}")
print(f"  valid plist, {len(check['StartCalendarInterval'])} calendar "
      f"entries, {len(plist.read_text().splitlines())} lines")
print("  launchctl bootstrap gui/$(id -u) "
      f"~/Library/LaunchAgents/{plist.name}")
