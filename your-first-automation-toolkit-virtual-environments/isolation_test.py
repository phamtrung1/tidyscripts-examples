"""Creates a brand-new virtual environment and shows it starts empty."""
import subprocess
import sys
import venv
from pathlib import Path

target = Path("fresh-env")
venv.create(target, with_pip=False, clear=True)
bin_dir = "Scripts" if sys.platform == "win32" else "bin"
fresh_python = target / bin_dir / "python"
print(f"Created {target}/ with its own {bin_dir}/python")

for label, exe in [("project env", sys.executable),
                   ("fresh-env", fresh_python)]:
    result = subprocess.run([str(exe), "-c", "import pandas"],
                            capture_output=True, text=True)
    if result.returncode == 0:
        status = "OK"
    else:
        status = result.stderr.strip().splitlines()[-1]
    print(f"{label:12} import pandas -> {status}")
