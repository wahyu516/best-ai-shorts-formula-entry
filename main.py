"""Best AI Shorts Formula entry (280-char gate).

Writes the formula to MAKEFUN_OUTPUT_DIR/entry.txt for the judge.
"""

import os
from pathlib import Path

ENTRY = "HOOK0-2 alarm06:00 balance moved:'I let AI farm testnet while I slept-one thing went wrong.' CAPTION karaoke3-5w Inter800 white/stroke72%,yellow numbers/failure. BEATS2-5 job,5-18 proof02/03:30/05,18-21 rehook,21-27 payoff,27-30 loopQ. TOOL9:16 same-seed,TTS1.05x-14LUFS,1080x1920"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
