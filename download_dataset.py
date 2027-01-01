"""Download the original UCI Bike Sharing archive and extract hour.csv."""
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile
from io import BytesIO

ROOT = Path(__file__).resolve().parent
URL = "https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip"

def main():
    target = ROOT / "hour.csv"
    if target.exists():
        print(f"Dataset already exists: {target}")
        return
    print("Downloading the official UCI Bike Sharing archive...")
    with urlopen(URL, timeout=60) as response:
        archive = response.read()
    with ZipFile(BytesIO(archive)) as zf:
        member = next((n for n in zf.namelist() if n.lower().endswith("hour.csv")), None)
        if member is None:
            raise FileNotFoundError("hour.csv was not present in the official UCI archive")
        target.write_bytes(zf.read(member))
    print(f"Saved {target} ({target.stat().st_size:,} bytes)")

if __name__ == "__main__":
    main()
