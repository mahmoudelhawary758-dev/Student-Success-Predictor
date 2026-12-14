
"""Download the original UCI Student Performance dataset."""
from pathlib import Path
from urllib.request import urlopen, Request
from zipfile import ZipFile
from io import BytesIO

BASE = Path(__file__).resolve().parent
DATA_DIR = BASE / "data"
DATA_DIR.mkdir(exist_ok=True)

TARGET = DATA_DIR / "student-mat.csv"
URL = "https://archive.ics.uci.edu/static/public/320/student+performance.zip"


def main():
    if TARGET.exists() and TARGET.stat().st_size > 1000:
        print(f"Dataset already exists: {TARGET}")
        return

    print("Downloading original UCI dataset...")

    try:
        request = Request(URL, headers={"User-Agent": "Mozilla/5.0"})

        with urlopen(request, timeout=60) as response:
            archive_bytes = response.read()

        with ZipFile(BytesIO(archive_bytes)) as outer_zip:

            # UCI archive contains another ZIP file
            nested_zip = next(
                (name for name in outer_zip.namelist()
                 if name.lower().endswith("student.zip")),
                None
            )

            if nested_zip:
                inner_bytes = outer_zip.read(nested_zip)
                inner_zip = ZipFile(BytesIO(inner_bytes))
            else:
                inner_zip = outer_zip

            csv_file = next(
                (name for name in inner_zip.namelist()
                 if name.lower().endswith("student-mat.csv")),
                None
            )

            if csv_file is None:
                raise FileNotFoundError(
                    "student-mat.csv was not found in UCI archive."
                )

            TARGET.write_bytes(inner_zip.read(csv_file))

        print(f"Dataset downloaded successfully: {TARGET}")
        print(f"File size: {TARGET.stat().st_size:,} bytes")

    except Exception as exc:
        raise SystemExit(f"Dataset download failed: {exc}")


if __name__ == "__main__":
    main()
