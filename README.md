# It Works on My Machine: One Line Excuse

[![Competition](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/airdropmenn-max/it-works-on-my-machine-excuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/airdropmenn-max/it-works-on-my-machine-excuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the [It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) bounty on [make.fun](https://make.fun).

## The line

> the button only breaks on the second click, and the client double-clicked it at 9:03 a.m. in front of the whole room.

One line, 117 characters, no trailing newline — the excuse that comes right
after "it works on my machine" when it very clearly does not work anywhere
else. The button only breaks on the second click, and the person who found
that out was the client, at 9:03 a.m., in front of the whole room.

Why this line: it names the exact thing that differs (the second click),
the exact hour it broke (9:03 a.m.), and the exact person watching (the
client, in front of the whole room) — and the failure is shown, not told:
the client's own double-click is what broke it.

## How it works

`main.py` (standard library only) writes the line to `entry.txt` in the
output directory — `$MAKEFUN_OUTPUT_DIR`, or `/output` by default.

```sh
python3 main.py
```

Re-running produces byte-identical output.
