"""Compare two folders by content and copy only what is new or changed."""
import hashlib
import shutil
import sys
from pathlib import Path


def scan(root):
    """Map relative path -> absolute path for every file under root."""
    return {p.relative_to(root).as_posix(): p
            for p in sorted(root.rglob("*")) if p.is_file()}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def differs(a, b):
    """Different size means changed; equal size needs a hash check."""
    if a.stat().st_size != b.stat().st_size:
        return True
    return sha256(a) != sha256(b)


def plan(src, dst):
    s, d = scan(src), scan(dst)
    new = [r for r in s if r not in d]
    changed = [r for r in s if r in d and differs(s[r], d[r])]
    same = len(s) - len(new) - len(changed)
    only_dst = [r for r in d if r not in s]
    return new, changed, same, only_dst


def main():
    apply = "--apply" in sys.argv
    src, dst = Path("src"), Path("dst")
    new, changed, same, only_dst = plan(src, dst)
    print(f"new: {len(new)}  changed: {len(changed)}  "
          f"unchanged: {same}  only in dst: {len(only_dst)}")
    for tag, rels in (("NEW", new), ("CHANGED", changed)):
        for rel in rels:
            print(f"  {tag:<8}{rel}")
    for rel in only_dst:
        print(f"  KEEP    {rel} (not in src, never deleted)")
    if not apply:
        print("Dry run: nothing copied. Add --apply to copy.")
        return
    for rel in new + changed:
        target = dst / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src / rel, target)
    print(f"Copied {len(new) + len(changed)} files, "
          f"skipped {same} unchanged.")


if __name__ == "__main__":
    main()
