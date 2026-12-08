[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/h05meigames2/fix-coding-agents-oneliner-08des26/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/h05meigames2/fix-coding-agents-oneliner-08des26/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

A program that writes one system-prompt sentence telling a coding agent to run the project's own tests before saying a task is done.

The sentence:

> Before you say a task is done, run the project's own tests and paste any failing output; never claim success for code you only read, not ran.

## Run

```sh
python3 main.py
```

This creates `/output` if needed, writes the sentence to `/output/entry.txt`,
and prints it.

## Bounty

Built for the make.fun bounty "One Sentence That Fixes Coding Agents":

https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b
