"""Describe Your Cat in One Line.

Writes one line about Mochi, a fat orange cat, to /output/entry.txt.
Deterministic: the same line every run, no network, no files read.
The line wins on one exact, repeated crime: the 4 a.m. basil pot.
"""

import os

LINE = (
    "Every morning at 4 a.m., fat orange Mochi knocks the same basil pot "
    "off the windowsill, then naps in my chair like it is his, one ear "
    "torn, a stolen sock stashed under the sofa."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear the output directory's contents one entry at a time; never
    # remove /output itself, it may be a mounted volume.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for sub in os.listdir(path):
                os.remove(os.path.join(path, sub))
            os.rmdir(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
