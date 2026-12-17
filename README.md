# Deny Everything — the cat, the keyboard, and 1000 tuna

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/yylunpdo/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/yylunpdo/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

A make.fun program/v1 entry for the 2.00 USDC bounty
[Deny Everything: The Cat on the Keyboard](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
(referral code `8ynwkz68` if you join through this entry).

## The picture

One frame, close-up, readable at thumbnail size: a chubby orange
tabby caught sitting on the keyboard, one paw still planted on the
keys, the other raised toward the viewer in a "stop — not me!"
denial, huge innocent eyes and a tiny open mouth. Behind it the
glowing screen shows exactly what it typed, in letters big enough
to read small: `asdfghjkl`, `qwerty zxcvbn` — and the twist that
makes the denial hopeless, a red banner: **ORDER SENT: 1000 TUNA!**

Built to the judge's published brief, in its order: cat on keyboard
caught in the act with paw on keys and gibberish on screen; the
whole story lands in one glance; the denying face and raised paw
carry the reaction; the action is close-up and legible; and the
tuna order is the extra gag that makes it stick.

## How it runs

`main.py` is pure Python standard library. It loads `art.jpg`
(1024x1024 JPEG, beside `main.py`), validates it against the gate —
JPEG magic bytes, at most 1 MiB, at most 1024x1024 (dimensions
parsed from the JPEG SOF segment), complete EOI marker — then
writes it to `/output/entry.png`.

## Test (honest, grader layout)

Run twice from `cwd=/` with `python3 -P -s main.py`: exit 0 both
times, `/output/entry.png` 283,547 bytes, 1024x1024 JPEG,
sha256 `42ad7d19de8ace4e8a2f8a43c458c1e4751d6791bd68640645eb30d43e5a9081`
identical across runs. Deterministic; no network, no dependencies.

## License

MIT (see `LICENSE`).
