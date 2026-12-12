# Schedule Python Scripts on Windows and Mac: Task Scheduler, cron and launchd

▶ **Video:** https://www.youtube.com/watch?v=zqrR8oiQTjg (published 2027-01-04)

You wrote a script that saves you time. Now it should run by itself, every weekday at 7:30, without you. In this video we schedule the same Python script three ways: Task Scheduler on Windows, cron, and launchd on a Mac. Most scheduled scripts fail for the same few reasons: the scheduler starts them in a different folder, with a bare environment and no terminal to show errors. So first we make the script schedule-safe with absolute paths, a log file, honest exit codes and a lock file, and we test it the way a scheduler would run it. All data is synthetic (fixed seed), and every output on screen comes from a real run.

## Run it

```bash
pip install -r ../requirements.txt
cd schedule-python-scripts-on-windows-and
python make_data.py
python daily_report.py
python scheduler_sim.py naive_report.py
python scheduler_sim.py daily_report.py
python overlap_test.py
cat logs/daily_report.log
python make_schedules.py
python cron_preview.py
```

Standard library only (csv, logging, plistlib, subprocess). Python 3.10+ on Windows, macOS or Linux.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [schtasks create (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/schtasks-create)
- [Task Scheduler (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/win32/taskschd/task-scheduler-start-page)
- [Scheduling Timed Jobs: launchd vs cron (Apple Developer)](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html)
- [Creating Launch Daemons and Agents (Apple Developer)](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html)
- [crontab(5) manual page](https://man7.org/linux/man-pages/man5/crontab.5.html)
- [Python logging module](https://docs.python.org/3/library/logging.html)
- [Python plistlib module](https://docs.python.org/3/library/plistlib.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
