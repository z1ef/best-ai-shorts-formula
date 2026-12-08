#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The formula is one dense, rerunnable recipe for a 30-second faceless AI
Short, squeezed into the competition's 1-280 character gate (279 chars).
It locks three things another creator could copy tomorrow:

  HOOK  -- the exact first two seconds: a phone alarm at 06:00 in close-up,
           the first spoken line, and the open loop it plants (how much
           did the AI make overnight?).
  CAPTION -- word-by-word captions in Montserrat at the bottom of frame;
           $ amounts and numbers highlighted yellow, because money is the
           payoff the loop is about.
  RETENTION -- a second-by-second beat map: the balance reveal, the agent's
           log at 02:00 / 03:30 / 05:00, the one failure, then the balance
           now and the question tomorrow's Short answers, looping back.

The tool chain (CapCut + ElevenLabs, 1080x1920, -14 LUFS) and the series
rule (same alarm frame, same captions, same closing question every Short)
are named in the same text, so the formula reruns unchanged the next day.

The entry text is written verbatim and deterministically, so two runs
produce identical bytes.
"""
import os

ENTRY = (
    "HOOK 0-2s: alarm 06:00 CU+'My AI farmed while I slept.' "
    "Loop: how much? "
    "CAP: word-by-word, Montserrat, bottom; $/nums yellow. "
    "BEATS: 2-8 balance up;02:00 swap,03:30 stake,05:00 fail;"
    "24-30 balance,'Tomorrow: sell?' "
    "CapCut+ElevenLabs,1080x1920,-14LUFS. "
    "Same alarm/captions/question"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Why the assert: the gate accepts only 1-280 characters, and the
    # formula text is fixed -- if a later edit ever pushes it past the
    # gate the entry would silently score zero, so fail loudly instead.
    assert 1 <= len(ENTRY) <= 280, (
        f"formula is {len(ENTRY)} chars, gate is 1-280"
    )
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader reads /output as another user: the file must be readable
    # by everyone (0644), not just its owner.
    os.chmod(out_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
