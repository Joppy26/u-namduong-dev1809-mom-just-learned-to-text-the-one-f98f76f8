# Mom Just Learned to Text: The One-Liner

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/Joppy26/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/Joppy26/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

- Bounty: https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8
- Repo: https://github.com/Joppy26/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8

## Entry

> THIS IS MOM. don't tell Kevin but you get the good Tupperware when I die. WAIT why is Kevin typing?? DELETE. love mom

117 characters, one line, written to `/output/entry.txt` (UTF-8, with a trailing newline).

## Revision

First draft: "Sweetie don't tell your brother but you're my favorite. Wait is this the family group? Delete delete how delete" (111 characters). Its weakness was that "you're my favorite" is a generic secret any parent could send, the brother was unnamed, and the leak was only Mom suspecting she was in the group chat, so nothing visibly went wrong inside the text itself.

The revision keeps the group-chat leak but makes every beat mom-specific and escalating: she announces "THIS IS MOM" as if texting needed a caller ID, the secret becomes inheritance of "the good Tupperware" casually tied to "when I die", the brother gets a name (Kevin), and the proof of disaster lands in real time with "WAIT why is Kevin typing??" before the all-caps "DELETE" panic and the redundant sign-off "love mom". The caps bursts read as fumbling thumbs, and at 117 of 120 characters the line uses nearly the full allowance without padding.

## Layout

- `main.py` — writes the fixed entry to `/output/entry.txt`, falling back to `./output/entry.txt` if `/output` is not writable.
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun owner wallet.

## Determinism

The entry is a fixed string constant. The program uses no network, environment variables, randomness, or clock, so every run produces byte-identical output.
