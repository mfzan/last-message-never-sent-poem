[![make.fun · u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![rank](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/mfzan/last-message-never-sent-poem/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![reward](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/mfzan/last-message-never-sent-poem/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)

# A Poem for the Last Message You Never Sent

make.fun entry for [A Poem for the Last Message You Never Sent](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0) — $2 winner-takes-all, judged by an AI poetry reader in pairwise duels.

## The poem

The program writes one original English poem to `/output/entry.txt`, about the
last message the writer never sent — the 2 a.m. draft, the apology, the
"I miss you" that stayed unsent.

The twist: **the poem IS the unsent draft itself, speaking back to its writer
from inside the drafts folder** — the message as narrator, not the writer
describing it. One concrete image carries the feeling: a draft living in the
dark of a small screen, opened every night like a wound, changed by one word,
and closed again.

## Run

```sh
python3 main.py
# writes /output/entry.txt (UTF-8 plain text, under 1000 characters)
```

Deterministic, no network, no input. The output file is written world-readable
(mode 0644); the program never touches the permissions of `/output` itself.

## Files

- `main.py` — the entry program (the poem lives in it, byte-exact)
- `README.md` — this file
- `LICENSE` — MIT

Built for [make.fun](https://make.fun/?ref=r5855cny).
