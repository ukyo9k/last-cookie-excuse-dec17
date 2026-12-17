#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout (make.fun entry).

Writes one funny line (1-120 characters) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable.

Working notes -- candidate lines drafted and weighed against the judge
brief (excuse first, then funny on first read, original, short and
well timed, family-friendly plain English, no brands or links):

1. Santa / evidence cleanup:
   "Santa said leave no crumbs as evidence, so technically I was
   just following instructions."
   Clear excuse, but "following instructions" is a well-worn frame
   and the Santa premise needs an invented order to work.

2. Stale-saving heroism:
   "It was about to go stale, so I heroically sacrificed my diet to
   save it from a lonely death."
   Warm and readable, but the stale-cookie rescue is a common
   mechanism and "lonely death" lands soft rather than sharp.

3. The cookie asked for it:
   "It stared at me all evening and whispered, 'Take me before
   someone less deserving does.'"
   Personification is charming, yet talking-food excuses are
   familiar, and the quote eats characters without a bigger payoff.

4. Quality control:
   "Quality control: someone had to verify the last cookie met the
   standard set by the first eleven."
   Strong structure and the "first eleven" quietly confesses to the
   rest of the plate, but quality-control tasting is a stock joke.

5. Crumbs as evidence:
   "The crumbs on my shirt are from investigating the crime scene,
   very thoroughly, with my mouth."
   Good visual denial, though it excuses the crumbs more directly
   than it excuses eating the cookie itself.

6. Saving Santa calories:
   "I was saving Santa from extra calories; heroism just happened
   to taste like gingerbread."
   Seasonal and neat, but it assumes a gingerbread cookie and the
   heroism/calories pairing is fairly predictable.

7. Lonely only child:
   "It looked so lonely on that big plate that leaving it there
   felt like a Christmas crime."
   Sweet rather than funny; the excuse is sentiment, and the final
   phrase does not twist anything established earlier.

8. Witness elimination (chosen mechanism):
   "It watched me eat all the other cookies, so I had to silence
   the only witness before it could tell Santa on me."
   This works as an excuse first -- it gives a (ridiculous) reason
   the last cookie specifically had to go -- then twists: the
   cookie is reframed as a witness, the eater as a culprit covering
   tracks, and Santa as the authority it would report to. The
   Christmas element arrives last, as the punchline, instead of
   being spent up front. It is plain, family-friendly English with
   no brands or links.

Revision after testing v1 (111 characters): the brief rewards
short and well timed, so the line was tightened to 88 characters.
"All the other cookies" became "the others" (the last-cookie
setup already supplies the plate), and "before it could tell
Santa on me" became "before it told Santa" so the sentence ends
on the punch word with no trailing filler. Nothing else changed:
the excuse, the witness twist, and Santa last all stay.
"""

from pathlib import Path

LINE = (
    "It watched me eat the others, so I had to silence "
    "the only witness before it told Santa."
)


def main() -> None:
    # Self-check against the gate: single line, 1-120 characters.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 120, f"entry length {len(LINE)} outside 1-120"
    assert LINE.strip(), "entry must not be only whitespace"

    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")

    print(f"Wrote {len(LINE)} characters to {out}: {LINE}")


if __name__ == "__main__":
    main()
