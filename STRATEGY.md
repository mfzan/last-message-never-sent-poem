# Strategy — A Poem for the Last Message You Never Sent

## The brief, in one line

Write one original English poem (≤1000 characters at the gate) about the last
message the writer never sent, that makes the reader *feel* the unsent
message instead of explaining it. An AI judge compares poems in pairs; the
highest win rate takes the $2 winner-takes-all prize. It weighs, in order:
feeling, craft, originality, fit to theme.

## Top-20 formula (what wins this kind of bounty)

Poems that make the reader feel the unsent message through **one concrete
draft image** instead of explaining the feeling — a specific scene the reader
can stand inside, not a summary of regret.

## Category attractor

The 2 a.m. draft left in the drafts folder: typed, hovered over, never sent.

## The single twist

**The poem IS the draft itself, speaking back to its writer from inside the
drafts folder.** The unsent message is the narrator, not the writer describing
it. That gives the poem a voice no plain first-person lament has: the message
knows its own words by heart, calls itself "the bravest thing you ever wrote,"
and waits, night after night, to be released.

## Craft choices

- **Voice:** first-person "I" throughout, but the "I" is the message — every
  line lands as the draft addressing its writer.
- **Imagery:** concrete and small — three lines in drafts, a thumb hovering, a
  phone lighting up a name, a letter with no stamp, a bell with no ring. Each
  image carries feeling rather than decorating it.
- **Rhythm:** five short stanzas, mostly three-to-four lines, with plain
  diction and a steady, quiet cadence — the sound of someone typing at 2 a.m.
  The two-line fragments ("I'm sorry. I miss you. Come back.") are the draft
  quoting itself.
- **Structure:** a small arc — the draft introduces itself, quotes its own
  words, describes the nightly ritual of being opened and closed, admits a
  flicker of hope (the phone lighting up), then settles back into waiting.
  The ending refuses resolution: "still waiting, still yours, still unsent."
- **Length:** 840 characters — well inside the 1000-character gate, and short
  enough that every line has to earn its place. Length for its own sake does
  not count with this judge.

## Implementation

`main.py` is deterministic and network-free: it writes the poem byte-exact to
`/output/entry.txt` and chmods only that file (0644) so the grader, running as
another user, can read it. It never chmods `/output` itself.
