"""Download the NHANES August 2021 - August 2023 files used in this project.

The files are saved in data/raw/ as SAS transport files (.xpt).
Files that are already present are not downloaded again.

Usage (from the project root):
    python scripts/download_data.py
"""

from pathlib import Path
from urllib.request import Request, urlopen

BASE_URL = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles"

FILES = {
    "DEMO_L": "Demographics (age, sex)",
    "BMX_L": "Body measures (BMI)",
    "BPXO_L": "Blood pressure, oscillometric readings",
    "SMQ_L": "Smoking questionnaire",
    "BPQ_L": "Blood pressure and cholesterol questionnaire",
    "COT_L": "Serum cotinine and hydroxycotinine",
}

# Every valid SAS transport file starts with this header.
XPT_SIGNATURE = b"HEADER RECORD"

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"


def download(name: str) -> Path:
    """Download one NHANES file and check that it is a valid XPT file."""
    target = RAW_DIR / f"{name}.xpt"
    if target.exists():
        print(f"{name}: already present, skipped")
        return target

    url = f"{BASE_URL}/{name}.xpt"
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(request, timeout=60) as response:
        content = response.read()

    if not content.startswith(XPT_SIGNATURE):
        raise ValueError(f"{name}: the downloaded file is not a valid XPT file ({url})")

    target.write_bytes(content)
    print(f"{name}: downloaded ({len(content) / 1_000_000:.1f} MB)")
    return target


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for name, description in FILES.items():
        print(f"- {description}")
        download(name)
    print(f"All files are in {RAW_DIR}")


if __name__ == "__main__":
    main()
