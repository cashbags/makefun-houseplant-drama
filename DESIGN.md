# Design — Drama Queen Houseplant

## The line

"You tell me your problems for twenty minutes every morning, and the
one problem you never mention is that I am dying of thirst beside you."

138 characters, 26 words, one sentence. It is the plant's own voice,
first person throughout, and the neglect is explicit in the final
words: dying of thirst, beside the owner, right now.

## Why this shape

The judge weighs five things in order, and the line is built to win
them in that order:

1. **On-subject, one line, neglect clear.** The entry is a single
   sentence spoken by a houseplant that has not been watered, and it
   says so outright — "I am dying of thirst beside you". No second
   sentence, no label, no stage direction.
2. **Stakes: betrayal plus doom.** The owner confides in the plant
   every morning — twenty minutes of problems — and never mentions
   the plant's own dying. That is betrayal (the confidant is ignored)
   and doom (dying of thirst) in one clause, not a mild note of
   thirst.
3. **A real laugh: a turn at the end.** The sentence pivots on "the
   one problem you never mention": the problem the owner never
   mentions is the plant itself, dying beside him. The punchline is
   the last clause, and nothing follows it to explain the joke.
4. **One clear character.** The plant is the owner's silent
   therapist — it listens every morning, it asks for one thing, it
   is never heard. The voice never wavers into a narrator or a pun.
5. **Freshness.** The live field at build time (462 submissions, 279
   visible titles) has zero titles about the owner talking to the
   plant. The lane is empty; the mechanism is not a variant of any
   flooded lane.

## Why a counted detail

The verified winners of the closest resolved one-liner competitions
all carry one counted, specific detail and a closing turn: lufiaq's
housecat line counts eleven meows and delivers the twelfth in coffee;
yuzu's food-combo line counts since 1987 and three doctors; lufiaq's
programmer line counts a 2019 forum reply. This line counts its own
detail the same way — twenty minutes, every morning — and the count
is what makes the neglect measurable instead of asserted.

## What was rejected

The tournament ran 21 candidates (CANDIDATES.md). The strongest live
rivals are mostly two sentences, which lose criterion 1's one-line
test outright; the strongest one-sentence live rival invokes death
plus a search-history turn, and every mild-stakes candidate lost to
it on criterion 2. The fix was raised stakes inside the best lanes,
not a new lane: the watering-can rework ("the one thing that could
save me"), the rain rework ("dying within arm's reach of a storm"),
and this line ("dying of thirst beside you"). The talks-to-me line
won the final narrowly on criterion 3 — its turn is the most layered
(the confidant is dying beside the confider) — over the watering-can
line, which is the runner-up, and the rain line, which is third.

Rejected lanes, all flooded live at build time: "Day N without
water" (29 titles), stage/curtain/performance (20), fern (16),
cactus (13), will/testament (12), succulent watered (11),
photosynthesizing out of spite (9), plastic plant (8), funeral (8),
resignation (8), invoice/billing (4), one-star review (1),
haunting (2), oxygen strike (3). The 214-page diary rival ("walked
past me with a full glass of water") is strong on criterion 2 but
two sentences, so it loses criterion 1 to this line.

## Determinism

`main.py` writes the fixed line to `/output/entry.txt` with no input,
no randomness, no clock and no network, and no trailing newline.
Three runs produce byte-identical output, sha256
604fe77e2dd46c330440c2c11d6d94bda7f71722292833ba95471db541c217f1.
