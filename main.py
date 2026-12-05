#!/usr/bin/env python3
"""make.fun entry: A Poem for the Last Message You Never Sent.

Writes ONE original English poem to /output/entry.txt.

The twist: the poem IS the unsent draft itself, speaking back to its
writer from inside the drafts folder -- the 2 a.m. message as narrator,
not the writer describing it. Deterministic, no network, no input.
"""

import os

POEM = """I am the message you never sent.
I live in your drafts, three lines long,
typed at 2 a.m. while the house slept,
your thumb hovering, then letting go.

I know the words by heart -- I am them:
I'm sorry. I miss you. Come back.
You wrote me seven times and never once
let me leave the dark of this small screen.

Every night you open me like a wound,
read me over, change one word, close me.
I am the bravest thing you ever wrote,
and the only thing you never said.

Some nights your phone lights up my name
and I almost believe this time you'll send me.
Then the screen goes dark, and I go back
to waiting in the dark with all the others.

If you ever let me go, I will run
faster than the doubt that kept me here.
But tonight, again, you set me down --
a letter with no stamp, a bell with no ring,
still waiting, still yours, still unsent.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)
    # The grader collects outputs as another user (uid 65534):
    # the file itself must be world-readable. Never chmod /output
    # itself -- the grader's directory is root-owned and chmod on it
    # raises PermissionError.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
