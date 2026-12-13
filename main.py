#!/usr/bin/env python3
"""One line, one trick: Mom's pork-and-chive dumplings.

Why this dish, out of everything that could taste like home?
Because dumplings were never a weeknight shortcut in our house.
They meant somebody had cleared the table, floured the board,
and decided the afternoon was worth spending on other people.
The wrappers were bought, if I am honest, but the filling was
never negotiable, and that is where this entry puts its weight.

Why this trick, out of everything she actually did?
Plenty of people season pork and chives well. Fewer people
remember the bowl of hot ginger-scallion water standing by
the chopping board, added a spoonful at a time while the
chopsticks kept circling in one direction only. That water
is the difference between a filling that is merely moist
and one that springs back, holds together, and then gives
up its juice all at once when your teeth break the skin.

So the line below is built in three beats, on purpose:
first the dish itself, plump and named plainly; then the
trick, beaten in until the texture changes; then the
payoff at the table -- the burst, the scald, and the
chili-vinegar you reach for before anyone tells you to.
No garnish, no second trick. One line has to earn its keep.

Running this program writes that single line, unchanged
every time, to entry.txt in the output directory named by
MAKEFUN_OUTPUT_DIR (falling back to /output), and leaves a
best-effort copy in the current directory for local checks.
"""

import os
from pathlib import Path

# The dish comes first because the trick means nothing
# floating free; it only matters inside this filling.
DISH_NAME = "Mom's plump pork-and-chive dumplings"

# Hot, not cold: the ginger and scallion need to bloom
# before their water ever meets the meat.
TRICK = "beat hot ginger-scallion water into the filling until springy"

# The ending is a warning as much as a promise. Anyone
# who has bitten too eagerly already knows the order:
# juice first, regret second, reaching for the dip third.
PAYOFF = "each bite bursts with savory juice, scalds your tongue"

# Chili-vinegar is not decoration here; its acid cuts
# the fat so the next dumpling tastes like the first.
DIP = "begs for chili-vinegar"

# The entry itself, kept as one exact line. The constants
# above document how it is assembled, but this literal is
# the text that gets written, so it can never drift.
ENTRY = "Mom's plump pork-and-chive dumplings: beat hot ginger-scallion water into the filling until springy, so each bite bursts with savory juice, scalds your tongue, and begs for chili-vinegar."

# Where the checker expects to find the result, and the
# name it expects to find it under.
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

# A trailing newline keeps the file friendly to ordinary
# text tools without adding a second line of content.
LINE_ENDING = "\n"


def render_entry() -> str:
    """Return the entry exactly as it should land on disk.

    Keeping rendering separate from writing means the text
    can be checked on its own, before any file is touched.
    """
    return ENTRY + LINE_ENDING


def check_entry(text: str) -> None:
    """Fail loudly if the line ever stops being one line.

    The whole point of the exercise is a single sentence
    carrying a dish and a trick, so guard both halves:
    the dish must be named, the trick must be present,
    and there must be exactly one line of it.
    """
    body = text.strip()
    if not body:
        raise ValueError("entry is empty; home deserves better")
    if LINE_ENDING in body:
        raise ValueError("entry must stay on one line")
    if DISH_NAME not in body:
        raise ValueError("entry lost the name of the dish")
    if TRICK not in body:
        raise ValueError("entry lost the trick that makes it home")
    if not body.endswith("."):
        raise ValueError("entry should end with a full stop")


def resolve_output_dir() -> Path:
    """Pick the output directory, honouring the environment.

    The checker sets MAKEFUN_OUTPUT_DIR; a person running
    this by hand may not, so fall back to the default.
    """
    configured = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    return Path(configured) if configured else Path(DEFAULT_OUTPUT_DIR)


def write_entry(output_dir: Path, text: str) -> Path:
    """Write the entry into output_dir and return its path.

    The directory is created if needed, because a fresh
    checkout or a fresh container rarely has it ready.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / ENTRY_FILENAME
    destination.write_text(text, encoding="utf-8")
    return destination


def write_local_copy(text: str) -> None:
    """Leave a copy beside the caller, if that is allowed.

    This is only a convenience for eyeballing the result
    locally, so a read-only working directory is not an
    error worth failing the whole run over.
    """
    try:
        Path(ENTRY_FILENAME).write_text(text, encoding="utf-8")
    except OSError:
        # The real output already landed; this copy is a
        # courtesy, and courtesies may quietly not happen.
        pass


def main() -> None:
    """Check the line, then write it where it belongs."""
    text = render_entry()
    check_entry(text)
    write_entry(resolve_output_dir(), text)
    write_local_copy(text)


if __name__ == "__main__":
    main()
