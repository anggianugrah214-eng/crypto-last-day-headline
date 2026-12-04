#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline — crypto's obituary, in one line — to
/output/entry.txt, as the make.fun bounty u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c requires.

The headline was chosen from several drafts against the judge's brief
(a veteran newspaper editor with a taste for dark humor; funniest first,
then sharpest, then reads like a real newspaper headline, one line, no
explanation):

  Draft A: "CRYPTO DEAD AT 17: MOURNERS ASKED TO SEND FIAT, NOT FLOWERS"
  Draft B: "CRYPTO DEAD AT 17: FAMILY ASKS THAT IN LIEU OF FLOWERS, YOU SEND FIAT"
  Draft C: "BITCOIN DIES AT 17; MILLIONS DISCOVER THEY NEVER OWNED ANYTHING"
  Draft D: "CRYPTO, 2009-2026: SURVIVED BY ITS INFLUENCERS AND NOTHING ELSE"
  Draft E: "CRYPTO DIES QUIETLY; ITS LAST WORDS WERE 'BUY THE DIP'"
  Draft F: "CRYPTO DEAD: HODLERS BURY DIGITAL GOLD, KEEP THE RECEIPTS"

Draft B won: it is the classic newspaper obituary formula (dead at 17 —
Bitcoin's genesis block was 2009, so crypto dies aged 17 in 2026), the
"in lieu of flowers" line is a real obituary convention, and the punchline
flips it — the family of a dead currency asks for real money. Dark humor,
headline voice, one line, 69 characters.
"""

import os

HEADLINE = "CRYPTO DEAD AT 17: FAMILY ASKS THAT IN LIEU OF FLOWERS, YOU SEND FIAT"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HEADLINE)
    print(f"wrote {len(HEADLINE)} chars to {path}")


if __name__ == "__main__":
    main()
