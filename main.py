"""One-line joke entry: Phone Dies at 1%.

Craft notes:
- The phone is an accomplice turned witness: it kept the unsent drafts,
  then spends its final percent exposing them.
- The counts are evidence, not habits: 14 drafts of the same library lie,
  all stamped 2:47 a.m. from bed, inside a 31-second death window.
- The last word is an already-happened fact ("Delivered."), not an
  attitude or a polite sign-off.
- Named person (Mom), exact time (2:47 a.m.), and verbatim fragments
  ('still at the library', 'Delivered.') are all present.
- Length: 139 characters / 139 bytes, inside the 1-140 character gate.
"""

import os

LINE = (
    "At 1%, my phone spent its last 31 seconds sending Mom all 14 unsent "
    "'still at the library' drafts, stamped 2:47 a.m. from bed: 'Delivered.'"
)


def main() -> None:
    # Print exactly the joke line, nothing else.
    print(LINE)
    output_dir = "/output"
    if os.path.isdir(output_dir):
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
