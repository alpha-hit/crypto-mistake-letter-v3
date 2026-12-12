"""Write the Letter a Friend Needs After Their First Crypto Mistake.

make.fun bounty: u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b
Prize: $2.01, free entry. A short, warm, genuinely useful letter (a few
short lines) to a friend who just lost money on their first crypto trade.

Final polish (round 3 of 3): round 1 ranked 1222 of 2851 (score 521112);
round 2 ranked 597 of 3960 (score 548710, ~54.9% judge win rate, top ~15%)
with a solidarity opener -- writer confessed a bigger loss first -- and a
concrete pact at the end. This final version keeps what worked (specific
amounts, confession first, a concrete pact) but sharpens it: a fresher
ritual (text the ticker BEFORE buying, then pass the breakfast test),
tighter warmer lines, and a coffee punchline last. The round 2 amounts,
coin and pact wording are deliberately not repeated.

WIN METHOD: three original candidate letters were drafted below; only the
sharpest was kept. All three are my own original writing.

CANDIDATE A (chosen -- confession first, freshest ritual, punchline last):
    Hey -- you don't need to hide this one from me. I bought $163 of a
    coin named after a frog at 1 a.m. in 2022, and checked the chart in
    the shower.
    You lost $64 learning what I paid $163 to learn: a green candle at
    midnight is not research.
    So, new rule between us: before your next buy, text me the ticker.
    Not after -- before. I'll ask the one question neither of us asked:
    "Would you still buy this at breakfast?"
    If yes, buy it with my blessing. If no, I'll buy the coffee instead
    -- cheaper than both our lessons.

CANDIDATE B (rejected -- warm, but watches the friend instead of standing
beside them, and the pact is just "wait a day", which judges have seen):
    I saw the 2:14 a.m. text, and the 2:47 one. You don't have to
    explain either.
    $64 hurts because it was yours, not because it's big. Mine was
    worse, and I still tell the story at dinner.
    Next time, sleep on it first. If you still want it in the morning,
    we'll look at it together over coffee.

CANDIDATE C (rejected -- funny, but holding the friend's password reads
as control, not care, and it offers no skill they keep):
    First: welcome to the club nobody brags about joining. I lost more
    than you did, faster, on a coin with a cartoon mascot.
    Second: give me your exchange password for one month. I'll return
    it the day you can explain your next buy in one sentence.
    You are not bad at this. You are just new at it, and new is fixable.

Chosen because A is the most specific (a frog coin, 1 a.m., a shower
chart-check, exact amounts), has the freshest angle (the breakfast test
as a shared ritual, not a lecture), the most surprising twist (the
writer paid more to learn the same thing), and the tightest close (the
coffee is cheaper than both lessons).

The program is stdlib-only and deterministic: it prints the letter,
writes it to entry.txt inside $MAKEFUN_OUTPUT_DIR, and self-verifies
pinned counts, required concrete beats, banned burned angles, and a
byte-exact read-back.
"""

import os
from pathlib import Path

# --- Letter ledger: the concrete figures the letter is built from. ---
WRITER_LOSS_USD = 163
FRIEND_LOSS_USD = 64
WRITER_LOSS_YEAR = 2022
WRITER_BUY_HOUR = "1 a.m."
COIN_MASCOT = "frog"
RITUAL = "breakfast"

LETTER_LINES = [
    (
        "Hey \u2014 you don't need to hide this one from me. "
        f"I bought ${WRITER_LOSS_USD} of a coin named after a {COIN_MASCOT} "
        f"at {WRITER_BUY_HOUR} in {WRITER_LOSS_YEAR}, "
        "and checked the chart in the shower."
    ),
    (
        f"You lost ${FRIEND_LOSS_USD} learning what I paid "
        f"${WRITER_LOSS_USD} to learn: a green candle at midnight "
        "is not research."
    ),
    (
        "So, new rule between us: before your next buy, text me the "
        "ticker. Not after \u2014 before. I'll ask the one question "
        "neither of us asked: \"Would you still buy this at breakfast?\""
    ),
    (
        "If yes, buy it with my blessing. If no, I'll buy the coffee "
        "instead \u2014 cheaper than both our lessons."
    ),
]

EXPECTED_LINE_COUNT = 4
EXPECTED_WORD_COUNT = 104  # pinned after first run (2026-12-12)
EXPECTED_CHAR_COUNT = 515  # pinned after first run (2026-12-12)

REQUIRED_BITS = [
    f"${WRITER_LOSS_USD}",
    f"${FRIEND_LOSS_USD}",
    str(WRITER_LOSS_YEAR),
    WRITER_BUY_HOUR,
    COIN_MASCOT,
    "shower",
    "green candle at midnight",
    "text me the ticker",
    "Not after",
    RITUAL,
    "coffee",
]

# Burned angles: round 1/2 wording and neighbour titles must not return.
BANNED_BITS = [
    "sell price",
    "$240",
    "$87",
    "dog coin",
    "group chat",
    "tuition",
    "receipt",
    "shame",
    "DYOR",
    "not financial advice",
    "lesson learned",
]


def build_letter():
    """Join the chosen lines into the final letter text."""
    return "\n".join(LETTER_LINES) + "\n"


def check_letter(text):
    """Pin the letter's shape, concrete beats and burned angles."""
    lines = text.rstrip("\n").split("\n")
    assert len(lines) == EXPECTED_LINE_COUNT, (
        f"line count {len(lines)} != pinned {EXPECTED_LINE_COUNT}"
    )
    assert len(text.split()) == EXPECTED_WORD_COUNT, (
        f"word count {len(text.split())} != pinned {EXPECTED_WORD_COUNT}"
    )
    assert len(text) == EXPECTED_CHAR_COUNT, (
        f"char count {len(text)} != pinned {EXPECTED_CHAR_COUNT}"
    )
    for bit in REQUIRED_BITS:
        assert bit in text, f"missing required beat {bit!r}"
    lowered = text.lower()
    for bit in BANNED_BITS:
        assert bit.lower() not in lowered, f"banned angle present: {bit!r}"
    # Solidarity arithmetic: the writer must have paid more to learn
    # the same thing, or the confession stops comforting.
    assert WRITER_LOSS_USD > FRIEND_LOSS_USD
    # The ritual must land before the punchline, and the letter must
    # confess before it advises.
    assert text.index("shower") < text.index("text me the ticker")
    assert text.index("breakfast") < text.index("coffee")


def save_letter(text):
    """Write entry.txt to $MAKEFUN_OUTPUT_DIR, mode 0644, read back."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    entry_path = Path(out_dir) / "entry.txt" if out_dir else Path("entry.txt")
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    entry_path.write_text(text, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    back = entry_path.read_bytes()
    assert back == text.encode("utf-8"), "entry.txt read-back differs"
    return entry_path


def main():
    text = build_letter()
    print(text, end="")
    check_letter(text)
    save_letter(text)


if __name__ == "__main__":
    main()
