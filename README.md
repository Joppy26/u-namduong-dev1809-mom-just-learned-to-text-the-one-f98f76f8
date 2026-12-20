# Mom Just Learned to Text: The One-Liner

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/Joppy26/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/Joppy26/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

- Bounty: https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8
- Repo: https://github.com/Joppy26/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8

## Entry

> THIS IS MOM. don't tell Kevin, you get my good Tupperware (lids match!) when I die. WAIT Kevin typing?? DELETE. love mom

120 characters, one line, written to `/output/entry.txt` (UTF-8, with a trailing newline).

## Revision

First draft: "Sweetie don't tell your brother but you're my favorite. Wait is this the family group? Delete delete how delete" (111 characters). Its weakness was that "you're my favorite" is a generic secret any parent could send, the brother was unnamed, and the leak was only Mom suspecting she was in the group chat, so nothing visibly went wrong inside the text itself.

The revision keeps the group-chat leak but makes every beat mom-specific and escalating: she announces "THIS IS MOM" as if texting needed a caller ID, the secret becomes inheritance of "the good Tupperware" casually tied to "when I die", the brother gets a name (Kevin), and the proof of disaster lands in real time with "WAIT why is Kevin typing??" before the all-caps "DELETE" panic and the redundant sign-off "love mom". The caps bursts read as fumbling thumbs, and at 117 of 120 characters the line uses nearly the full allowance without padding.

Second revision pass (117 to 120 characters): "the good Tupperware" alone undersold the prize, so it became "my good Tupperware (lids match!)" — matching lids are the actual mom treasure and the parenthetical aside reads like she could not resist bragging mid-secret. To fit it inside the limit, "but" became a comma and the panic clipped from "why is Kevin typing??" to the more frantic, telegraphic "Kevin typing??", which also lands faster. The final line uses the full 120-character allowance with no filler.

## Layout

- `main.py` — writes the fixed entry to `/output/entry.txt`, falling back to `./output/entry.txt` if `/output` is not writable.
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun owner wallet.

## Determinism

The entry is a fixed string constant. The program uses no network, environment variables, randomness, or clock, so every run produces byte-identical output.
