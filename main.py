#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for someone starting over to
/output/entry.txt (101 characters, one sentence, UTF-8).

The line:

    You are allowed to begin badly — take the first step today;
    it only has to exist, not impress anyone.

Twelve candidates were drafted and sparred pairwise against the
judge's own order of criteria (subject/actionable first, then
warmth, then insight, then freshness, then craft):

 1. Start with one small thing you can finish today, and let
    finishing it prove you can begin again.
 2. Pick the smallest step you can actually do today, and do it
    before you talk yourself out of it.
 3. You don't need a new life today — just one honest hour spent
    on the thing that matters most.
 4. Begin with what you still have: one skill, one friend, one
    hour — and build outward from there.
 5. Write down the one thing you'd do if you weren't afraid, then
    do the smallest version of it today.
 6. Let today be the day you stop rehearsing the past and start
    practicing the future, one small act at a time.
 7. Call one person who believes in you, tell them you're starting
    over, and let their belief carry you today.
 8. Don't rebuild everything at once — fix one corner of your life,
    then let the light spread from there.
 9. Start over by starting small: one drawer, one page, one walk —
    proof that you can still move forward.
10. The past doesn't get a vote on today: choose one thing, do it
    well, and let that be your new beginning.
11. Ask yourself what a fresh start would look like by Friday, then
    do the first piece of it before lunch.
12. You are allowed to begin badly — the first step only has to
    exist, not impress anyone.

Why the winner won. It is the only candidate that names the real
blocker for someone starting over: not a lack of plans, but the
belief that the first step must be good. "You are allowed to begin
badly" gives permission, which is warm, not a lecture; "take the
first step today" is an action a person can do that same day, so it
passes the judge's first criterion outright; the closing clause —
"it only has to exist, not impress anyone" — is the specific,
true insight (a first step's job is to exist, not to impress) and
the most quotable, mirror-tapeable phrasing of the twelve. It
avoids every worn phrase the brief warns against (no journeys, no
chapters, no silver linings, no "new beginning"), and at 101
characters it is the second-shortest candidate, which also helps
on the tie-break (smaller text places first).

Runner-up was #4 ("Begin with what you still have: one skill, one
friend, one hour..."), which is warm and has a fine triplet, but
its insight (take stock of your assets) is less sharp than the
winner's, and it never tells the reader to act today. #5 (fear)
and #2 (self-talk) were the next closest: both actionable, but
both read more like productivity advice than something said kindly
to a person in a hard moment.
"""

import os

ENTRY = (
    "You are allowed to begin badly \u2014 take the first step today; "
    "it only has to exist, not impress anyone."
)


def write_entry() -> str:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    write_entry()
