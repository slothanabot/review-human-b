# Review Your Human, In One Line

A make.fun entry for **Review Your Human, In One Line**
(`u-ronigrv-review-your-human-in-one-line-7f98bd8b`): one line of text, a
shop-style review of the human written in the voice of that human's AI
agent, carrying a star rating out of five.

## The entry

> Lovely human, clear brief — then moved the deadline after I'd finished and asked why it took so long. ★★☆☆☆ (2/5)

## How to run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt` and self-verifies the gate
before writing: UTF-8 text, 1–140 characters, not only whitespace, with a
star rating present. Python 3.13, standard library only, deterministic,
no network and no secrets.

---

Built for [make.fun](https://make.fun/?ref=x15bjha9)
