import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def safe_hostname(name):
    if not name or not all(ch.isalnum() or ch in "-_" for ch in name):
        raise ValueError("Invalid hostname")
    return name

def backup(inventory_path=ROOT / "inventory.json", output_dir=ROOT / "output"):
    inventory = json.loads(Path(inventory_path).read_text(encoding="utf-8"))
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    saved = []
    for item in inventory:
        hostname = safe_hostname(item["hostname"])
        fixture = (ROOT / item["fixture"]).resolve()
        if not fixture.is_relative_to((ROOT / "fixtures").resolve()):
            raise ValueError("Fixture outside approved folder")
        content = fixture.read_text(encoding="utf-8")
        if "hostname " not in content:
            raise ValueError(f"Missing hostname in {fixture}")
        dest = output_dir / (hostname + ".txt")
        dest.write_text(content, encoding="utf-8")
        saved.append(str(dest))
    return saved

if __name__ == "__main__":
    for path in backup():
        print("LAB BACKUP:", path)
