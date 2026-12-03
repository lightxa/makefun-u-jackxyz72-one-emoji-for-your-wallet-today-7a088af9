"""One Emoji for Your Wallet Today.

Writes exactly one emoji to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``
(default ``/output``). Pure stdlib, deterministic, no network at runtime.

The entry
----------
U+1FAE0 MELTING FACE

Why this emoji, against the judge's five criteria in order:

1. It shows what a wallet looks like today: a wallet melting away.
   The face is literally dissolving, which is what a portfolio does
   on a red day, value dripping off it hour by hour.
2. Funniest: the comic hit is instant. A face melting into a puddle
   is slapstick, and applied to money it lands as "my wallet is
   melting in front of me and all I can do is watch".
3. Painfully accurate: not just sad, not just broke, but actively
   losing shape. The wallet is not empty yet, it is mid-collapse,
   which is exactly how a bad trading day feels.
4. Instantly understood: every trader knows the melting face. No
   explanation needed, no obscure symbol, it reads in a glance.
5. Exactly one single emoji and nothing else: no words, no letters,
   no numbers, no punctuation, no second emoji, no trailing newline.
"""

import os

# The entry: exactly one emoji, U+1FAE0 MELTING FACE.
ENTRY = "\U0001FAE0"

MAX_CHARS = 280


def gate_check(text):
    """Mirror the sealed scorer's gate.

    Returns ``None`` when *text* is valid, otherwise an error message.
    The gate checks: UTF-8 text, 1 to 280 characters, not only
    whitespace. The judge's own criterion 5 adds: exactly one single
    emoji and nothing else, so this also rejects any second code point.
    """
    if not isinstance(text, str):
        return "entry is not text"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8 text"
    if len(text) < 1:
        return "entry is empty"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the 280 character limit" % len(text)
    if not text.strip():
        return "entry is only whitespace"
    if len(text) != 1:
        return "entry is %d characters, not exactly one emoji" % len(text)
    return None


def main():
    error = gate_check(ENTRY)
    if error is not None:
        raise SystemExit("invalid entry: %s" % error)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
