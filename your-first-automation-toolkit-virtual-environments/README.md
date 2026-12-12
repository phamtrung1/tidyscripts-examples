# Python Automation Setup for Beginners: Virtual Environments, Project Folders and Logging

▶ **Video:** https://www.youtube.com/watch?v=bqvZa_k_1z0 (published 2027-01-20)

Most first automation scripts break for reasons that have nothing to do with the script: the wrong Python runs it, a package gets upgraded for another project, it is started from a different folder, or it fails while nobody is watching. In this video we set up a small toolkit once: a virtual environment per project, a pinned requirements file, a standard project folder created by a script, paths built from the script's own location, and logging to both the screen and a file. Then we run a small weekly report that uses all of it. The sample data is synthetic (generated with a fixed seed), and every output on screen is from the real run.

## Run it

```bash
pip install -r ../requirements.txt
cd your-first-automation-toolkit-virtual-environments
python check_env.py
python isolation_test.py
python pin_requirements.py
python new_project.py weekly-sales
python make_data.py
python cwd_gotcha.py
python log_levels.py
python weekly-sales/main.py
python export_visuals.py
tail -n 5 weekly-sales/logs/run.log
python weekly-sales/main.py > /dev/null && grep -c 'Run started' weekly-sales/logs/run.log
```

Python 3.10+ with pandas and openpyxl (pip install pandas openpyxl). Everything else is standard library: venv, importlib.metadata, pathlib, logging.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [venv — Creation of virtual environments](https://docs.python.org/3/library/venv.html)
- [Install packages in a virtual environment using pip and venv (Python Packaging User Guide)](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/)
- [pip requirements file format](https://pip.pypa.io/en/stable/reference/requirements-file-format/)
- [pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/)
- [importlib.metadata](https://docs.python.org/3/library/importlib.metadata.html)
- [pathlib — Object-oriented filesystem paths](https://docs.python.org/3/library/pathlib.html)
- [Logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [logging.handlers.RotatingFileHandler](https://docs.python.org/3/library/logging.handlers.html#rotatingfilehandler)
- [Python environments in VS Code](https://code.visualstudio.com/docs/python/environments)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
