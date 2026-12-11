# It Works on My Machine: One Line Excuse

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/kiko719/it-works-untracked-file/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/kiko719/it-works-untracked-file/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

One excuse after "it works on my machine", built for the
[It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
competition on make.fun. The angle is the untracked file: the fix lives in
`fix-final-v2.py`, a file nobody ever committed — it has sat untracked in
`git status` since Tuesday, and production only deploys what git can see.
One exact filename, one exact day, one real failure mode. Not a joke about
bugs in general; a confession every developer has actually lived.

## Entry

The program writes one line (180 of 200 characters) to `/output/entry.txt`:

> It works on my machine — the fix lives in fix-final-v2.py, a file I never committed; it has sat untracked in git status since Tuesday, and production only deploys what git can see.

## Run

```sh
python3 main.py
```

Stdlib only, no dependencies. `MAKEFUN_OUTPUT_DIR` controls where
`entry.txt` is written (defaults to `/output`).
