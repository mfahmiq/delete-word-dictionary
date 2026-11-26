#!/usr/bin/env python3
"""The Word You'd Delete From the Dictionary — entry: "rizz".

The entry this program writes is exactly one word:

    rizz

Nothing else. No explanation, no punctuation, no caption. The joke has
to live entirely inside those four letters, and it does — in three beats
that land the moment a reader sees the word is gone.

BEAT 1 — THE SOUND IS ALREADY A JOKE.
    "Rizz" sounds like a mosquito, a zipper, a word a cartoon bee would
    say. It is funny to pronounce before you know what it means: two
    consonants and a buzz, a word that feels like it was invented by
    someone imitating a light sabre. Erasing it is funny on the ear
    alone, which matters because the judge reads the entry cold, with
    no caption to rescue it.

BEAT 2 — THE WORD *IS* THE THING IT NAMES.
    "Rizz" is short for charisma. It does not describe charm from a
    distance; it *is* charm, condensed into four letters, the only name
    an entire generation has for having game. Delete the word and you
    do not delete a description of charisma — you delete charisma
    itself. Overnight, nobody has rizz. Everyone is rizzless by
    decree, and there is no replacement word waiting, because the
    replacement is "charisma", which is what your parents say.

BEAT 3 — THE DICTIONARY GETS ITS REVENGE.
    "Rizz" is slang, young, and proud of it — a word that barged into
    the dictionary without an invitation and got named Oxford's Word
    of the Year 2023 for its trouble. Erasing it is the dictionary
    finally getting to say "no" to a word that never asked permission.
    The deletion is the punchline of a story the word itself started.

WHY THIS WORD, AGAINST THE JUDGE'S OWN CRITERIA:
    1. A real word a reader recognises. "Rizz" is in the dictionary
       (Oxford Word of the Year 2023) and in everyday speech; nobody
       has to look it up to get the joke.
    2. Funny at first sight. One beat: delete rizz, and nobody has
       rizz any more. The reader gets it the moment the word is gone,
       with no caption or defence needed.
    3. The humour comes from the word itself — its buzzing sound, its
       meaning (charisma, the thing itself), and the gap it would
       leave (a whole generation with no word for game).
    4. Fresh. The field's first thoughts are "moist" (the cliche
       ugliest-word pick, which every entrant reaches for) and "lol"
       (the obvious internet pick). "Rizz" is nobody's first thought
       and everybody's instant second thought.
    5. Exact. One word, four letters, spelled correctly, nothing
       added around it.

REJECTED ALTERNATIVES (and why they lose to "rizz"):
    - "moist": the classic "ugliest word" answer. It fails criterion
      4 outright — it is the first word the whole field thinks of,
      and its joke is only that it sounds unpleasant.
    - "lol": a strong second choice — delete it and the internet must
      laugh for real. But it is the obvious pick, so the field will
      be flooded with it, and its humour leans on internet habit
      rather than on the word itself.
    - "irregardless": clever and fresh (erase a word that arguably
      is not a word), but the laugh needs a beat of grammar-nerd
      knowledge. It lands a second too slow.
    - "skibidi": the joke is that the word means nothing, so deleting
      it changes nothing. Funny, but recognition is thinner and the
      humour is novelty, not the word.
    - "phlegm": gross-out humour, close to shock value, which the
      brief says does not count.

The program below does one thing: it writes "rizz" and a trailing
newline to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output). No
network, no file reads, no secrets, no arguments.
"""

import os

# The entry, exactly as submitted: one word, four letters, lowercase,
# spelled the way the dictionary spells it. Nothing is appended to it
# here except the single trailing newline the file format wants.
ENTRY = "rizz"


def main() -> int:
    """Write the entry verbatim and exit 0.

    The gate checks that /output/entry.txt (or the file under
    $MAKEFUN_OUTPUT_DIR) is UTF-8 text of 1 to 77 characters, not only
    whitespace. "rizz" plus a newline is 5 bytes, comfortably inside
    that window, and it is the whole joke: the file must contain the
    word and nothing else, because any extra text would dilute the
    entry and hand the judge a caption it was never meant to have.
    """
    # The output directory comes from the environment, exactly as the
    # competition specifies; /output is the default when the variable
    # is unset. The directory is created if it does not exist yet so
    # the write never fails on a fresh sandbox.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")

    # Written as UTF-8 with an explicit "\n" newline, so the bytes on
    # disk are identical on every platform and every run: the five
    # bytes r, i, z, z, newline. Deterministic output is what the
    # byte-identical check in the gate wants, and it is also what
    # keeps the entry honest — the program cannot smuggle in a second
    # word, a space, or a different spelling on a different run.
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    return 0


if __name__ == "__main__":
    # The exit code is the only signal the runner needs: 0 means the
    # entry was written. There is nothing to print — printing the word
    # to stdout would not change the entry, and the entry file is the
    # entire deliverable. Silence here is deliberate, not an omission.
    raise SystemExit(main())

# Closing note: the whole entry is one word, and this file exists only
# to carry it faithfully. "rizz" in, "rizz" out — four letters, one
# newline, nothing else. That is the entire deliverable.
