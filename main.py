"""
Fridge-light one-liner for the make.fun 3 a.m. leftover bounty.

The line is spoken by the fridge light: it names the leftover being
eaten, the excuse whispered mid-bite, who gets blamed at breakfast,
and turns on its final clause.
"""

import hashlib
import os

LINE = (
    "I lit Grandma's potato salad while you whispered 'she'd hate waste' "
    "between bites. Blame Uncle Ray at breakfast; he fears mayonnaise, "
    "the perfect suspect."
)
EXPECTED_BYTES = 154
EXPECTED_SHA256 = "702aa0c265b78cce35addccef95e3aa1eab6072e7c16cf30cf15996a179b11b1"


def main():
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
