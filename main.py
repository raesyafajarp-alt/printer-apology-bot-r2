"""printer-apology-bot (round 2): write one original printer apology to /output/entry.txt.

The entry is a single fixed, hand-written line (deterministic: no random
numbers, no clock, no network, no input files). It is a misdirected-print joke:

- Setup: the printer apologises for printing someone's payslip to the whole
  office (a real printer mishap: the job landed on the wrong destination).
- Turn: instead of blaming a jam or the cheap paper, it offers a corporate
  excuse for the breach.
- Punchline at the end: it thought "transparency" was a company value.

It is tight, it is true to printer life (jobs landing on the wrong printer
are an everyday office pain), and it is a line someone would repeat to a
coworker.

Why this line, against the judge's brief, in order:
1. It is on subject: a genuine apology from the printer to its office,
   with the printer's own mishap in it.
2. The laugh lands on the surprise: the payslip went to everyone, and the
   printer defends it as transparency.
3. It is earned by real printer truth: a job printed to the wrong
   destination is something printers actually do to people.
4. The angle is fresh: not a jam, not low ink, not too many copies - a
   confidentiality breach dressed as a company value.
5. Every word works; the punchline ("transparency was a company value")
   is the last phrase.
"""

import os

# The judge's gate: /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only white space. Guard it here so a future edit to
# the line can never silently produce an invalid entry.
MAX_CHARS = 120

JOKE = (
    "Sorry I printed your payslip to everyone in the office. "
    "I thought transparency was a company value."
)

assert 1 <= len(JOKE.strip()) <= MAX_CHARS, "joke outside the 1-120 char gate"
assert "\n" not in JOKE.strip(), "joke must be a single line"
assert JOKE == JOKE.strip(), "joke must not carry leading/trailing whitespace"


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    # Re-read what was written and re-check the gate on the real output,
    # so a write failure can never silently pass as a valid entry.
    written = open(out_path, encoding="utf-8").read()
    assert written == JOKE, "written entry differs from the joke"
    assert 1 <= len(written.strip()) <= MAX_CHARS, "written entry outside gate"


if __name__ == "__main__":
    main()
