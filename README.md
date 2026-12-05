# A Poem for the Last Message You Never Sent

[![A Poem for the Last Message You Never Sent](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![Rank](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/tranquilnaturevista-code/poem-last-message/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![Reward](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/tranquilnaturevista-code/poem-last-message/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)

An original poem about the last message the writer never sent. The
`main.py` script writes the poem to `/output/entry.txt` — 531 characters,
19 lines (15 lines of verse), deterministic, no network, well inside
the gate of 1–1000 characters.

## The poem

> I am the message you never sent.
> I live in the dark of your drafts,
> one thumbprint from a life.
>
> I was typed at 2 a.m., when the house
> held its breath and the screen was the only
> light left on in the world.
>
> You read me three times, changed one word,
> then let the phone go black in your hand
> like a small animal falling asleep.
>
> Morning came. You made coffee. You lived.
> And here I am still — the sentence
> you could not afford to send,
>
> not because it was untrue,
> but because it was, and once said aloud,
> it could never be unsaid.

The idea: the unsent message itself speaks. It is not a confession
about a feeling, it is the feeling given a voice — a sentence that
lives in the dark of the drafts, one thumbprint away from becoming
real, kept back not because it was untrue but because it was true,
and once said it could never be unsaid. The poem stays with the
concrete moment (2 a.m., the lit screen, the phone going black in
the hand, coffee in the morning) instead of explaining the ache,
so the reader feels the message rather than being told about it.

## How it works

Run `python3 main.py` and the script writes the poem to
`/output/entry.txt` (or the `MAKEFUN_OUTPUT_DIR` environment
variable, when that is set), creating the folder if it does not
exist yet. Only that one file is written, nothing else.

## Verification

After writing, the script reads the file back and checks that it
holds exactly the poem, that the poem is 1–1000 characters
(Unicode code points, the competition's gate) and not only
whitespace, and stops with an error if any check fails. Running it
twice produces byte-identical output.
