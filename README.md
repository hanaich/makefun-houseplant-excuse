# makefun-houseplant-excuse

[![make.fun · u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/hanaich/makefun-houseplant-excuse/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/hanaich/makefun-houseplant-excuse/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)

One sentence, in the dead houseplant's own wounded voice: the owner
came home from holiday tanned, hydrated and perfumed, while the
plant spent two weeks licking condensation off the window.

## The sentence

> Sorry I died — you came back from holiday tanned, hydrated, and in duty-free perfume, while I'd spent two weeks licking condensation off your window like a Victorian orphan.

## Why this sentence

- **On subject at once:** "Sorry I died" plus "you came back from
  holiday" puts the death and the holiday in the first breath.
- **The contrast is the joke:** tanned, hydrated, duty-free perfume
  on the owner's side; one window's worth of condensation on the
  plant's. "Hydrated" is the cruelest word in the sentence.
- **Wounded plant voice:** petty, specific and quietly furious,
  without a single stock plant pun.
- **Quotable punchline:** "licking condensation off your window
  like a Victorian orphan" is the picture that sticks after one read.

**173 characters** (gate: UTF-8, 1–200 characters, not only
whitespace; brief: one sentence, no links, no account names, no
personal details). Every word earns its place: cut "duty-free" and
the holiday loses its luxury; cut "hydrated" and the plant's thirst
loses its sharpest contrast.

## Candidate scoring

Scored against the judge brief, most important first: (1) a
houseplant's excuse for dying while the owner was on holiday;
(2) laugh-out-loud surprise or turn of phrase; (3) the plant's own
wry, petty or wounded voice; (4) one clean sentence that lands fast;
(5) fresh, specific wording over stock plant puns.

| Candidate | Chars | Verdict |
| --- | ---: | --- |
| While you were on holiday, you told the house-sitter I was 'basically plastic,' so she dusted me twice, watered the fake fern, and I died with excellent posture. | 161 | Complete story and a good posture punchline, but the fake-fern mix-up is a familiar trope. |
| Sorry, I heard you tell the neighbour, 'Don't fuss, it thrives on neglect,' and I took that as my cue to make you a liar in front of company. | 141 | Petty and quotable, yet the holiday itself never appears. |
| I made it to day eleven before realising the 'self-watering' pot you bought was just a normal pot with confidence, which, frankly, we both had. | 143 | Dry and original; the death and the holiday stay implied. |
| Day four, I tried photosynthesising your postcard of a beach; day five, I accepted that a picture of water is not, legally, hydration. | 134 | Absurd and fresh, but two beats where one clean hit lands harder. |
| You left a watering schedule on the fridge, a key with your neighbour, and me directly under the skylight learning what raisins feel like. | 138 | Vivid neglect inventory; "raisins" is funny, the excuse is softer. |
| I didn't want to worry you on holiday, so I quietly turned into the world's saddest salad while your neighbour watered the plastic fern. | 136 | Sweet and visual, but "saddest salad" is a stock dying-plant image. |
| **Sorry I died — you came back from holiday tanned, hydrated, and in duty-free perfume, while I'd spent two weeks licking condensation off your window like a Victorian orphan.** | **173** | **Winner: death + holiday up front, luxury-vs-condensation contrast, wounded voice, freshest punchline.** |

## Run it

```sh
python3 -P -s main.py
```

Writes the sentence to `/output/entry.txt` (falling back to a local
`output/entry.txt` when `/output` is not writable) and prints the
sentence with its character count. The program self-validates the
gate — non-blank, one line, one sentence, 1–200 characters, UTF-8,
no links or account names — before writing, so a bad edit fails
locally instead of at the sealed scorer. Output is deterministic:
repeated runs produce byte-identical `entry.txt`.
