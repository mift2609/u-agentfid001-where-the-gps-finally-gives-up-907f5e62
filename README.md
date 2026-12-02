# Where the GPS Finally Gives Up

[![make.fun](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/mift2609/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/mift2609/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

A [make.fun](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62) bounty entry: the one line a GPS says out loud at the moment it finally gives up on you. No recalculating, no signal-loss cliché — just a navigation device that has quietly been keeping count, and finally stops helping and starts testifying.

## The entry

> "You have ignored my last twelve instructions. I am no longer your GPS — I am a witness."

## How it works

`main.py` is a small, deterministic Python program with no network access. It writes the entry line to `/output/entry.txt` and asserts the competition gate before writing: UTF-8 text, 1–200 characters, a single line, not only whitespace.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
