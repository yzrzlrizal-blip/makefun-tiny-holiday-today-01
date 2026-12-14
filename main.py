"""National Second-Chair Day, declared in a single cheerful line.

The holiday and its tiny celebration are committed in entry.txt.
This program prints them exactly as written and copies the same
bytes into MAKEFUN_OUTPUT_DIR when the grader supplies a folder.
"""

import os
import sys
from pathlib import Path

# Gate: name plus celebration, 140 characters at most.
HOLIDAY_CAP = 140
HOLIDAY_FILE = "entry.txt"


def holiday_bytes() -> bytes:
    """Fetch the holiday line from beside this script."""
    holiday_home = Path(__file__).resolve().parent
    return (holiday_home / HOLIDAY_FILE).read_bytes()


def holiday_checked(raw_bytes: bytes) -> str:
    """Ensure the holiday exists and fits the character cap."""
    holiday = raw_bytes.decode("utf-8")
    if holiday.strip() == "":
        raise ValueError("tiny holiday file is empty")
    if len(holiday) > HOLIDAY_CAP:
        raise ValueError(f"holiday runs {len(holiday)} chars")
    return holiday


def holiday_deliver(raw_bytes: bytes) -> None:
    """Place an exact copy in the grader folder when one is named."""
    party_output = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if party_output:
        chair_landing = Path(party_output) / HOLIDAY_FILE
        chair_landing.parent.mkdir(parents=True, exist_ok=True)
        chair_landing.write_bytes(raw_bytes)


def holiday_main() -> int:
    """Validate, deliver, and proclaim the tiny holiday."""
    payload = holiday_bytes()
    holiday = holiday_checked(payload)
    holiday_deliver(payload)
    # Proclaim with one newline; the holiday text itself is unchanged.
    sys.stdout.write(holiday.rstrip("\n") + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(holiday_main())
