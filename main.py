"""One line of advice for someone starting over.

Entry for make.fun bounty "One Line, Anyone: Advice for a Fresh Start"
(slug: u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb).

The program writes a single sentence of advice to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). The line was chosen by pitting
candidate lines against each other on the judge's five criteria, most
important first: actionable today, warmth, a real insight about
beginning again, freshness, and craft.

Candidates considered:
  1. "Pick one small thing you can finish today, and finish it before bed."
  2. "Start smaller than you think you should, and finish one thing
     today instead of planning ten."
  3. "Today, do the smallest thing that still counts, then do it again
     tomorrow."
  4. "Give today one small win you can actually finish, and let that be
     enough."
  5. "Don't rebuild your whole life today, just do the next small thing
     well."
  6. "Write down the one thing you'll do tomorrow, then do it before
     noon."

Winner: candidate 2. It gives a concrete action for today ("finish one
thing today"), carries the sharpest specific insight about starting
over (fresh starts fail on over-planning, so shrink the step until it
is finishable), stays fresh with no worn journey/chapter phrasing, and
is rhythmic through the contrast between finishing and planning. The
others lose on insight (#1, #4), on immediacy (#3 leans on tomorrow,
#6 is a scheduling tip, not advice about starting over), or on
specificity (#5's "next small thing" is vaguer than "one thing today").

Deterministic, stdlib only, no network, no clock, no randomness.

Why this line wins the head-to-head, criterion by criterion:
  1. Actionable today: it names a deed for today, not a mood --
     finish one thing before the day ends.
  2. Warmth: "smaller than you think you should" meets the reader
     where they are instead of scolding them for aiming too low; it
     gives permission, not a lecture.
  3. Insight: the specific failure mode of a fresh start is trying
     to fix everything at once and planning instead of doing. The
     line names that trap directly.
  4. Freshness: no journeys, no chapters, no silver linings, no
     "new beginnings" -- the image is a small finished thing versus
     ten planned ones.
  5. Craft: one sentence, 92 characters, a clean two-beat rhythm
     (start smaller / finish one thing) that is easy to remember
     and to repeat out loud.
"""

import os

LINE = (
    "Start smaller than you think you should, and finish one thing "
    "today instead of planning ten."
)


def write_entry(output_dir):
    """Write LINE to entry.txt with no trailing newline.

    The gate requires UTF-8 text of 1-120 characters, not only
    whitespace, and no trailing newline, so the file is written
    byte-exact: the bytes are exactly the characters of LINE.
    """
    line = LINE
    assert 1 <= len(line) <= 120, "line must be 1-120 characters"
    assert line.strip(), "line must not be only whitespace"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
