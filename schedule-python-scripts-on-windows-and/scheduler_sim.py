"""Runs a script the way a scheduler does: other folder, bare environment."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

script = Path(__file__).resolve().parent / sys.argv[1]
env = {"PATH": "/usr/bin:/bin"}             # cron's default PATH
if "SYSTEMROOT" in os.environ:              # Windows needs this one
    env["SYSTEMROOT"] = os.environ["SYSTEMROOT"]

with tempfile.TemporaryDirectory() as start_in:
    p = subprocess.run([sys.executable, str(script), *sys.argv[2:]],
                       cwd=start_in, env=env, capture_output=True,
                       text=True)
    print(f"ran {script.name} from an empty folder, PATH={env['PATH']}")
    print("  " + (p.stdout + p.stderr).strip().replace("\n", "\n  "))
    left = sorted(x.name for x in Path(start_in).iterdir())
    print(f"exit code: {p.returncode}")
    print(f"files written to the start folder: {', '.join(left) or 'none'}")
sys.exit(p.returncode)
