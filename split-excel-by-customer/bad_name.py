"""Shows why customer names can't be used as file names directly."""
from pathlib import Path
name = "A/B Testing Co."
try:
    Path("by_customer", f"{name}_orders.xlsx").write_text("x")
    print("saved")
except OSError as e:
    print(f"{type(e).__name__}: {e.strerror} -> '{name}' contains a slash")
