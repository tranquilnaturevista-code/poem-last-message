# STRATEGY.md — A Poem for the Last Message You Never Sent

## The idea in one paragraph

Give the unsent message itself a voice. Instead of a writer
describing how it feels not to send a message, the poem is spoken
by the message waiting in the drafts: typed at 2 a.m., read three
times, one word changed, then left behind when the phone goes
black. It survives the night and is still there in the morning,
kept back not because it was untrue but because it was true — and
once said aloud, it could never be unsaid. The angle is fresh (the
draft as narrator) while the feeling stays exactly on theme: the
ache of a message that never left.

## Why this shape (against the judge's brief, in order)

1. **Feeling first.** The judge weighs most heavily how strongly
   the poem captures the feeling of the unsent message, making the
   reader feel it rather than explaining it. So the poem never
   explains: no line says "I miss you" or "I regret it". The
   feeling arrives through the scene — the house holding its
   breath, the screen the only light left on, the phone going
   black like a small animal falling asleep — and through the
   closing turn, which names the real reason messages stay
   unsent: their truth makes them irreversible.
2. **Imagery that carries, not decorates.** Every image does
   emotional work: "one thumbprint from a life" (how close the
   message came to being sent), the screen as the only light (the
   loneliness of 2 a.m.), the phone as a small animal falling
   asleep (tenderness toward the device that holds the words),
   "Morning came. You made coffee. You lived." (life going on
   around the message that did not).
3. **Rhythm and language.** Short, controlled lines with a steady
   fall; enjambment carries the reader forward ("the screen was
   the only / light left on in the world"); the final stanza slows
   to a near-standstill on "it could never be unsaid", the line
   the whole poem is built to land on. Plain diction throughout —
   no word the writer at 2 a.m. would not have used.
4. **Originality.** The familiar sentiment ("I never told you")
   is stated nowhere. The fresh angle — the message narrating its
   own abandonment — plus the specific, unglamorous details
   (three readings, one changed word, coffee in the morning) keep
   it from reading like a generic love poem.
5. **Fit to theme.** Every stanza is about the same message, the
   same night, the same unsent sentence. Nothing in the poem is
   about anything else.

## Length

The gate is 1–1000 characters; the sponsor's text mentions 2000,
but the sealed gate scorer enforces 1000, so the poem is written
to the gate. It lands well under the cap, and the tie-break
favours the smaller text on an exact tie, so no padding was added:
"length for its own sake does not count", per the judge's brief.

## Technical notes

- `main.py` (Python 3.13, standard library only) writes exactly
  one file, `/output/entry.txt`, and nothing else; no network.
- After writing, the script reads the file back and verifies it
  holds exactly the poem, is 1–1000 characters and not only
  whitespace, exiting non-zero on any failure. Two runs produce
  byte-identical output.
