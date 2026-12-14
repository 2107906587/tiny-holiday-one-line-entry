"""Name a Tiny Holiday for Today -- a one-line make.fun entry.

The entry
---------
National Good Mug Day: use the mug you're saving for a better life, make
tea at 9:47, and finish it before checking your phone again.

How it was built
----------------
The brief asked for two things in at most 140 characters: a memorable
holiday name, and one concrete way to celebrate it today. That pairing
ruled out grand sentiments immediately. A holiday nobody can actually
observe before bedtime is just a greeting card, so I went looking for a
ritual that takes minutes, costs nothing, and uses something already in
the kitchen cupboard.

Almost every home has that one mug. It might be the heavy ceramic one, the
one with no chips, the one a friend gave you, or the one that simply feels
too nice for an ordinary Tuesday. It sits behind the everyday mugs while
its owner waits for a worthier occasion that never quite announces itself.
That small, slightly embarrassing habit became the centre of the piece,
because it is warm rather than clever: the joke is on the person saving
their own life for later, which is most of us.

The name came first and stayed. "National Good Mug Day" is deliberately
over-formal for such a tiny act, and that mismatch is where the humour
lives. Calling it "Good Mug" rather than "Best Mug" matters too. "Best"
sounds like a competition; "good" sounds like the word you would actually
use while reaching past it for the chipped one. The name is short enough
to remember after one reading and specific enough to picture.

The celebration then had to be a single ritual, not a list. Early drafts
tried to stack activities -- light a candle, call a friend, sit by a
window -- and each addition made the holiday feel more like homework.
Cutting everything except the mug, the tea, and the phone left one clear
picture: a person finally using the nice thing, at a stated minute, and
protecting those few minutes from the usual interruption. The time 9:47
is intentionally un-round. "At nine" sounds like an instruction on a
poster; "at 9:47" sounds like tonight, after the dishes, when the day is
nearly done and there is just enough of it left to reclaim.

Tea was chosen over coffee for a practical reason as much as a poetic
one. Coffee at 9:47 at night argues with tomorrow morning; tea belongs to
the end of the day and asks for nothing afterwards. It also takes just
long enough to steep that the maker has to stand in the kitchen doing
nothing for a moment, which quietly becomes part of the ceremony. A
holiday that can be observed in pyjamas, with the kettle still warm, is a
holiday that might actually happen instead of being admired and postponed
like the mug itself.

The ending carries the twist. Finishing a cup of tea sounds too small to
be a celebration until the last words reveal what it is being finished
before: checking your phone again. That final phrase reframes the whole
line. The holiday is not really about crockery; it is about giving one
ordinary pleasure your full attention before the feed takes it back. The
self-deprecation stays gentle -- nobody is mocked, and the reader is
invited to recognise themselves rather than laugh at someone else.

Revision history
----------------
First draft: several candidate holidays were sketched, including a day
for the loneliest sock that survived the dryer and a day for eating
instant noodles with the fork saved for guests. Both had a concrete prop,
but the sock required wearing something odd all evening and the fork
depended on having guests' cutlery at all. The mug survived because
nearly everyone owns one and the ritual needs no audience.

Second pass: the celebration was trimmed from a small programme of
activities down to one act. A clause explaining that the mug represented
deferred happiness was deleted outright; the line works better when the
reader supplies that meaning themselves. The phrase "for a better life"
was kept because it quietly says the same thing without explaining it.

Third pass: the ending was rewritten. An earlier version ended with
drinking the tea "hot for once", which was cosy but predictable. Moving
the phone to the final words gave the line a present-day sting and made
the last few words do the work, which is where a one-liner earns its
keep. Character count was checked after every change and the final line
lands at 133 characters, inside the 140-character limit with a little
room to spare rather than trimmed to the bone.

Fourth pass: the supporting text was expanded to record why tea and the
9:47 start time were chosen, after a re-read showed those details were
doing quiet work in the line without ever being justified. The entry
itself was left untouched in this pass; when a one-liner already lands,
the honest revision is sometimes to explain it better rather than to keep
fiddling with wording that is already carrying its weight. A final check
confirmed the name can be said aloud in one breath and the celebration
can be completed, start to finish, in under ten minutes with no special
equipment beyond a kettle.

What this program does
----------------------
Running the module writes the entry, exactly as printed above and with no
trailing newline, to /output/entry.txt, creating the /output directory
first if it does not already exist. Nothing else is printed or written.
"""

import os

ENTRY = (
    "National Good Mug Day: use the mug you're saving for a better life, "
    "make tea at 9:47, and finish it before checking your phone again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
