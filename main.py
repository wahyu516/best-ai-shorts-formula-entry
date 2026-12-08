"""Best AI Shorts Formula entry.

Writes the formula to MAKEFUN_OUTPUT_DIR/entry.txt for the judge.
"""

import os
from pathlib import Path

ENTRY = """THE THREE-LOCK AI SHORTS FORMULA

Lock 1 — Hook (0-2s): Open on the finished result, never the setup. Frame: the payoff object filling 70% of a 9:16 screen, one moving element, no logo, no greeting. First line formula: "I let [agent/tool] do [job] while I [absent activity] — one thing went wrong." Say it and show it in the same second; the open loop is the unnamed failure, promised again at second 20.

Lock 2 — Captions: Word-by-word karaoke captions, 3-5 words per line, bold sans (Inter ExtraBold or Montserrat 800), white with a 4px black stroke, lower-third at 72% height, never covering the subject's face or the payoff object. Highlight only numbers, names and the failure word in yellow; everything else stays white, so the eye is dragged to the proof. One caption change per beat, synced to the voice, never ahead of it.

Lock 3 — Retention beats (30s map): 0-2 hook + open loop. 2-5 context in one line ("It had one job and a $5 budget"). 5-18 three proof beats, one fact each, cut every 3-4 seconds, each beat ends on a number. 18-21 re-hook: "Then at 05:00 it broke its own rule." 21-27 payoff: show the result and answer the loop. 27-30 loop-back ending: repeat the opening frame with one word changed and ask the question tomorrow's Short answers, so a replay feels seamless.

Tool chain (fixed settings, rerun daily): script in a notes app from the beat map; visuals generated 9:16, same seed family and style prompt per series; voice TTS at 1.05x, -14 LUFS; captions auto-generated then hand-checked for numbers; edit at 1080x1920, cuts on beat, music ducked -18dB under voice; export H.264, captions burned in.

Applied — "I Let My AI Farm a Testnet While I Slept" (30s, faceless):
0-2s: Phone alarm 06:00 fills the frame, wallet balance already changed behind it. Line: "I let my AI farm a testnet while I slept — one thing went wrong." Caption highlights: AI, slept, wrong.
2-5s: Dark room, agent dashboard glowing. "One job: claim every faucet, spend nothing."
5-9s: Timestamp 02:00, faucet claim lands. "02:00 — first claim, zero gas spent."
9-13s: 03:30, quest checklist ticks itself. "03:30 — three quests done, still asleep."
13-18s: 05:00, a red warning flashes. "05:00 — it tried to sign something it shouldn't."
18-21s: Zoom on the blocked signature. Re-hook: "The guardrail caught it. Barely."
21-27s: Balance now, side by side with last night. "Balance up, wallet safe, lesson logged."
27-30s: Same alarm frame, time now 06:00 tomorrow. "Tonight it farms again — with a tighter leash. Will it behave?" Loop closes into the opening alarm.

Series carry-over: same opening frame type, same caption font/placement/highlight rule, same beat timestamps, same closing question shape. Only the job, the three numbers and the one failure change — viewers learn the rhythm in two episodes and stay for the failure.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
