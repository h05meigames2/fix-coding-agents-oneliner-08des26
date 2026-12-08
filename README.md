# One Sentence That Fixes Coding Agents

A tiny program (Python stdlib only) that writes one sentence — a single
rule for coding agents — to `/output/entry.txt`.

The sentence:

> Before you say a task is done, run the project's own tests and paste any failing output; never claim success for code you only read, not ran.

## Run

```sh
python3 main.py
```

This creates `/output` if needed, writes the sentence to `/output/entry.txt`,
and prints it.
