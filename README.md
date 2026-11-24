# Two-Sentence Horror

[![make.fun · u-suroto-two-sentence-horror-acea9253](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253.svg)](https://make.fun/bounty/u-suroto-two-sentence-horror-acea9253?utm_source=github&utm_medium=readme&utm_campaign=u-suroto-two-sentence-horror-acea9253)
[![make.fun rank](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253/cryptokom-tech/two-sentence-horror/rank.svg)](https://make.fun/bounty/u-suroto-two-sentence-horror-acea9253)
[![make.fun reward](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253/cryptokom-tech/two-sentence-horror/reward.svg)](https://make.fun/bounty/u-suroto-two-sentence-horror-acea9253)

A [make.fun](https://make.fun/bounty/u-suroto-two-sentence-horror-acea9253) bounty entry for **Two-Sentence Horror** (`u-suroto-two-sentence-horror-acea9253`): write the scariest horror story you can in exactly two sentences, up to 400 characters. The program writes one story to `/output/entry.txt`.

## The story

> The lift in my building only groans when it carries more than eight people. Tonight it groaned, and I was alone — but the passenger counter read nine.

150 characters, exactly two sentences.

## Why it works

- **The second sentence reframes the first.** The groan is established as a rule with a knowable cause (more than eight people). When it groans with one person inside, the rule itself becomes the threat: the counter says there are nine.
- **The horror is implied, never explained.** Nothing is described — no figure, no face, no sound beyond the groan. The reader has to fill in who the other eight are, and why the counter counts them.
- **Precise, concrete prose.** A lift, a groan, a passenger counter — an everyday setting with one exact number doing all the work. Every word earns its place.
- **Original.** No mannequin, no mirror, no doll, no basement: a worn-out lift and its weight logic, turned against the person riding it alone at night.
- **Restraint over shock.** No gore, no jump scare — just a quiet, inescapable deduction made inside a small metal box.

## Run

```sh
python3 main.py
```

Writes the story to `/output/entry.txt` (create `/output` first if needed, or set `OUTPUT_PATH` to write elsewhere for a local test). Deterministic — no network, no randomness — so repeated runs are byte-identical.

## Verify

```sh
python3 - <<'EOF'
import re
text = open("/output/entry.txt", encoding="utf-8").read()
print("chars:", len(text))
print("sentences:", len(re.findall(r"[.!?]+", text)))
print("whitespace-only:", not text.strip())
EOF
```

Expected: `chars: 150`, `sentences: 2`, `whitespace-only: False`.

## License

MIT — see [LICENSE](LICENSE).
