"""Bus one-sentence excuse entry for make.fun.

The bounty asks for exactly one sentence: the excuse a bus gives
for driving right past your stop, judged on theme fit, comic
voice, concrete specificity, and a consequence that lands.

The frozen line makes the stranded rider pay for a rescue. A
third-grader left her inhaler and $9 lunch money in seat 6 at
7:20; stopping would have cost the child both, so the rider's
$22 taxi is reframed as buying them back before the 8 o'clock
bell. Every specific is causal: delete the inhaler and nobody
defenseless is at stake, delete seat 6 or 7:20 and the loss has
no place or moment, delete the $22 taxi and the rider bears no
cost, delete the bell and there is no deadline forcing the bus
past the stop. The money coheres: $9 at risk, $22 spent by the
victim to save it, which is exactly the unfair arithmetic the
excuse is proud of.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.
"""

import hashlib
import os

ENTRY = (
    "A third-grader left her inhaler and $9 lunch money in seat 6 "
    "at 7:20, and stopping for you would have cost her both, so "
    "your $22 taxi bought them back before the 8 o'clock bell."
)
MAX_ENTRY_CHARS = 200  # bounty gate: entry.txt holds 1-200 characters
# SHA-256 of the frozen judged line (177 characters, 177 bytes),
# checked on every run so an accidental edit fails loudly instead
# of shipping a different, unjudged sentence to the harness.
ENTRY_SHA256 = "7b6a6927705bdc0bc4d87a9fd01ba9da6284fe91871a62197a69255d4bb229a4"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate.

    Length, single-line shape, one terminal period, and the
    SHA-256 pin are checked before anything is written, so drift
    from the judged wording stops the run instead of silently
    shipping a variant.
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside 1..{MAX_ENTRY_CHARS}")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one trimmed line")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in ENTRY for mark in "!?"):
        raise ValueError("entry must not hide a second sentence")
    if "  " in ENTRY or "\t" in ENTRY:
        raise ValueError("entry must use single spaces only")
    if len(ENTRY.encode("utf-8")) > MAX_ENTRY_CHARS:
        raise ValueError("entry bytes exceed the bounty gate")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError("entry bytes drifted from the frozen judged line")


def main() -> None:
    """Validate the frozen line, then write it to entry.txt.

    The write goes to a temp file in the output directory and is
    renamed over entry.txt, so the harness can never read a
    half-written entry if the run is interrupted mid-write.
    """
    check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
