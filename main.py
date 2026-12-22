#!/usr/bin/env python3
"""Custody of the Desk -- Empty Mug, 3 PM: One Text, 160 Characters.

Brief: one text, at most 160 characters, on an empty mug at 3 PM.
It must land on first read; a generic "need coffee" line loses.

Three original candidates drafted for this entry:
  1. "3:04 PM: my mug's been empty so long its coffee ring has filed
     for custody of the desk. Send a refill, or I'm replying 'per my
     last email' to everyone." (151 chars)
     Chosen. The coffee ring -- the one thing an empty mug leaves
     behind -- becomes a legal claimant, which is a fresh image no
     generic caffeine plea has. Then the text turns into a hostage
     note: refill me, or the whole office gets the most passive-
     aggressive sentence in corporate English. Two beats, both
     concrete, both instantly understood.
  2. "3:00 PM. My mug is empty, my inbox has 47 unread, and somehow
     I'm the one who got refilled with meetings. Send coffee or a
     believable fainting spell." (149 chars)
     Rejected: "refilled with meetings" is a neat inversion, but the
     inbox detail is a second scene competing with the mug, and the
     fainting-spell ending asks for rescue instead of landing a
     threat the reader has personally feared sending.
  3. "3 PM status: mug empty, brain buffering at 12%, last coffee was
     a rumor at 9:40. If I reply 'per my last email,' I've officially
     become the office ghost." (153 chars)
     Rejected: the numbers are specific and "buffering at 12%" is
     vivid, but it is a status report rather than a text to someone,
     and the ghost ending fades out where candidate 1 escalates.
"""

import os
from pathlib import Path

# Revision pass: "to everyone" was vague about who suffers; spending
# the spare characters on "to the whole office" names the hostages,
# raises the stakes of the threat, and lands at 159 of 160 characters.
LINE = (
    "3:04 PM: my mug's been empty so long its coffee ring has filed "
    "for custody of the desk. Send a refill, or I'm replying "
    "'per my last email' to the whole office."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"text is {len(LINE)} chars, limit is 160"
    assert "\n" not in LINE, "entry must be a single text"
    assert LINE == LINE.strip(), "entry must not carry stray whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
