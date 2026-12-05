"""Write one original poem about the last message never sent.

Standard library only. Writes exactly one file, entry.txt, into the
directory given by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

POEM = """Drafts, 2:14 a.m.

The apology lives in my drafts folder now,
a small grey ghost that learned my thumbprint.
I wrote it at 2:14, when the house had gone quiet
and the fridge hummed its one low note.
I rewrote the first line seven times —
sorry, then sorry, then sorry again —
until the word went soft in my mouth
like a mint sucked down to nothing.

The cursor blinks — a lighthouse with no shore.
It has outlasted every version of brave I own.
Outside, the streetlight paints the wall amber;
my phone warms my palm like a held hand,
like something alive that still believes in me,
like a small animal asleep in the dark.

I tell myself I'll send it in the morning.
Morning comes. The draft stays.
Some messages are not letters. They are rooms
we keep walking past, lights on, door ajar,
waiting for a version of us who knocks.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
