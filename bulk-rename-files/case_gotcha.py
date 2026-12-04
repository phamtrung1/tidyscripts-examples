from pathlib import Path
print("Files in inbox named photo.*:", [p.name for p in Path("inbox").glob("photo.*")])
print("Path('inbox/photo.jpg').exists() ->", Path("inbox/photo.jpg").exists())
