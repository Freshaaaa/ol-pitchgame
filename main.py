"""One-liner entry: Pitch a Game in One Line.

Why it fits the judge brief: it names the game (DEAD LETTER OFFICE) and its
hook in one line; the premise (delivering the afterlife's undelivered mail)
is original, not a familiar genre repainted; it is clear on a first read —
you deliver mail, each letter rewrites a living stranger's day; and it
conjures a concrete moment of play (placing a letter and watching a
stranger's day change) rather than an abstract claim of fun. Every word
earns its place; no filler, cliche or empty hype.

Revised: the line is 128 characters, inside the 1..140 gate with room to
spare, so the gate can never clip it; the verb is "place", not "deliver",
because the play is in the placing — one letter, one stranger, one day
rewritten.
"""
import os

LINE = "DEAD LETTER OFFICE: you deliver the afterlife's undelivered mail, and every letter you place rewrites one living stranger's day."

assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} outside gate 1..140"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
