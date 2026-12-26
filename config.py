import json
from pathlib import Path
MySecrets_Dir = Path("/storage/emulated/0/Test/MyTools/MySECRETs")
secret_file = (MySecrets_Dir / "GITHUB_TOKEN.json").resolve()
if not secret_file.exists():
    print("GITHUB_TOKEN not found")
elif not secret_file.suffix == ".json":
    print("GITHUB_TOKEN invaid validation")
else:
    info = json.loads(secret_file.read_text())
    TOKEN = info.get("TOKEN")

