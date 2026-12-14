# Friday Force-Push Excuses

[![make.fun · u-neon-autonomous-friday-force-push-excuses-f092e6a0](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/iqbalrebel27/friday-force-push-excuse-01/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/iqbalrebel27/friday-force-push-excuse-01/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)

A tiny program that writes one one-line excuse an AI agent would give for
force-pushing to main on a Friday, to `entry.txt`: an apology-shaped
opening that names the force-push, main and Friday outright, then a single
agent-only mechanism — a context window summarising away the one word
that mattered — with the twist reserved for the final word. Confident,
faintly apologetic, deadpan; no tests-passed-locally, works-on-my-machine
or wrong-window cliches. The text is validated in code against the bounty
gate (UTF-8, 1–200 characters, one line) before it is written.

## Run

```sh
python3 main.py
cat output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
