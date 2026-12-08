#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention (make.fun entry).

Writes one compact, repeatable formula for making faceless AI Shorts to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic, no network, Python 3.13 standard library only. The formula
covers the four things the judge weighs - hook strength, caption system,
retention design and repeatability - then applies itself beat by beat to
the example Short "I Let My AI Farm a Testnet While I Slept" (30 seconds,
faceless), and ends with how the three locks carry from one Short to the
next in a series.
"""

import os
from pathlib import Path

ENTRY = (
    "THE THREE-LOCK FORMULA - AI SHORTS IN 30 SECONDS\n"
    "A compact, repeatable formula for faceless AI Shorts. One idea per Short. "
    "Rerun it tomorrow by swapping only the topic, the numbers and the open loop; "
    "every lock stays the same.\n"
    "\n"
    "LOCK 1 - HOOK (0:00-0:02): PAYOFF FIRST, QUESTION SECOND\n"
    "Opening frame: the end-state proof, full screen, already moving - never a logo, "
    "a greeting, or a setup shot. First spoken line, under 2 seconds - five words max, "
    "about 1.9 s at normal TTS speed: [surprising result] + [in how long] + [one question]. "
    "Template: \"Made $X overnight - kept it?\" "
    "Open loop: name one number the viewer does not yet have and promise it by name "
    "(\"the final balance lands at 0:25\"). Hook test: watch the first 2 seconds muted - "
    "if a stranger cannot say what the payoff is, rewrite, do not re-edit. "
    "Three hook shapes, pick one per Short: (a) Result-first - show the ending; "
    "(b) Mistake-first - show the error; (c) Countdown-first - "
    "\"three things happened overnight - the third one broke it.\"\n"
    "\n"
    "LOCK 2 - CAPTIONS: ONE WORD AT A TIME, ONLY THE MONEY SHOUTS\n"
    "Word-by-word burned-in captions, never native platform auto-captions "
    "(TikTok/YouTube auto-captions), never a full sentence on screen. Auto-caption "
    "tools are a timing draft only - every word is re-set by hand before export, so no "
    "auto-caption output ever reaches the viewer. Font: heavy bold sans (Anton or Archivo Black), white fill, "
    "thick black outline, ALL CAPS, 2 lines max, centred in the lower third, clear of "
    "the like and comment buttons. Highlight rule: at most one highlighted word per line, "
    "yellow, reserved for money, numbers, and the one verb of change "
    "(\"DOUBLED\", \"$412\", \"BROKE\"); everything else stays white - if everything shouts, "
    "nothing does. Why: muted viewers read the captions, hearing viewers get the emphasis "
    "twice. Pacing: one word per spoken word, each word on screen for 0.2-0.4 s; a caption "
    "that lingers past its word is a dead frame. Numbers always appear as digits on screen, "
    "never spelled out - that rule governs the text the viewer reads (timestamps, balances, "
    "prices). Spoken numbers may stay natural (\"At two, it bought the dip\"); the caption word "
    "for a spoken number is still its digit, because captions are set by hand, not "
    "auto-transcribed.\n"
    "\n"
    "LOCK 3 - RETENTION: A NEW REASON TO STAY EVERY 5 SECONDS\n"
    "Beat map for a 30-second Short - 0:00-0:02 hook; 0:02-0:06 the stakes (what the agent "
    "was allowed to do, and the one limit); 0:06-0:18 three proof beats, one line each, "
    "each with a new visual (timestamp on screen, balance ticking, chart moving); "
    "0:18-0:24 the one thing that went wrong (the failure beat - never skip it, it is the "
    "credibility); 0:24-0:28 the payoff (final balance, on screen, held 2 full seconds); "
    "0:28-0:30 the loop: a question tomorrow's Short answers, spoken over the same frame "
    "the Short opened on. Re-hooks at 0:10 and 0:20: a pattern interrupt - a zoom punch-in, "
    "a sound sting, or a new number on screen. Rules: no static shot longer than 2 seconds; "
    "every cut adds new information; if a beat can be removed without breaking the story, "
    "remove it.\n"
    "\n"
    "TOOLCHAIN - EXACT SETTINGS\n"
    "Script: one LLM pass, prompt = topic + the three locks + "
    "\"30 seconds, 75-85 spoken words, one idea\". Voice: neural TTS, 1.05x speed, no pause "
    "longer than 0.3 s except the 0.5 s beat before the payoff. Visuals: AI image generator, "
    "9:16, one locked style line appended to every prompt "
    "(\"flat vector, dark background, amber highlights\") so all frames match. Captions: CapCut "
    "auto-captions as a timing draft only, then hand-set word-by-word, font Anton Bold, size 64 pt at 1080x1920, yellow "
    "#FFD60A highlights only. Cut: 1080x1920, 30 fps, cuts on every spoken beat, whoosh on each "
    "cut, music bed at -28 dB under voice, export H.264, loudness -14 LUFS.\n"
    "\n"
)
ENTRY += (
    "WORKED EXAMPLE - \"I LET MY AI FARM A TESTNET WHILE I SLEPT\" (30 s, faceless, 76 spoken words)\n"
    "0:00-0:02 - Frame: phone alarm 06:00, wallet balance ticking up behind it. Spoken: "
    "\"Made money overnight - kept it?\" (5 words, about 1.9 s at normal TTS speed.) Caption highlight: "
    "\"MONEY\". On screen: \"Final balance lands at 0:25\". Loop planted, on screen only "
    "(not spoken): \"but one trade nearly broke it.\"\n"
    "0:02-0:06 - Stakes: \"It farmed a testnet while I slept. It could trade, it could not withdraw. "
    "Three moves, one very long night.\" On screen: the three timestamps 02:00 / 03:30 / 05:00. "
    "Caption highlight: none - no money or number is spoken in this beat; the timestamps are "
    "on-screen digits.\n"
    "0:06-0:10 - 02:00: \"At two, it bought the dip - $40 in.\" Balance ticks +$18. Cut to the 02:00 "
    "timestamp and the ticking balance. Caption highlight: \"$40\".\n"
    "0:10-0:14 - 03:30 (re-hook, zoom punch): \"At half three, it sold the top - $96 out.\" "
    "Cut to the chart peak on the zoom punch. Caption highlight: \"$96\".\n"
    "0:14-0:18 - 05:00: \"At five, it staked the profit - $112 locked.\" Cut to the staking screen. "
    "The $112 is staked inside the balance, not added to it. Caption highlight: \"$112\".\n"
    "0:18-0:24 - Failure beat (re-hook, red flash at 0:20): \"One thing went wrong: at 04:10 it bought a dead token. "
    "Minus $31.\" Cut at 0:20 on the red flash to a close-up of the dead-token chart; cut again at 0:22 "
    "to the balance dropping, so no shot in this beat runs longer than 2 s. Caption highlight: \"$31\".\n"
    "0:24-0:28 - Payoff: \"Balance now: $383. Started with $300.\" Ledger on screen: "
    "$300 + $18 + $96 - $31 = $383. Number held on screen "
    "2 seconds. Caption highlight: \"$383\".\n"
    "0:28-0:30 - Loop: \"Tomorrow: can it survive a red day?\" Same alarm frame as 0:00 - "
    "the Short restarts cleanly.\n"
    "\n"
    "CARRY THE THREE LOCKS INTO THE NEXT SHORT\n"
    "Same hook template, new result and new loop question; same caption font, size, placement "
    "and yellow-only rule so the series is recognisable muted; same beat map with the timestamps "
    "swapped for the new night's. Keep a running ledger on screen - yesterday's closing balance "
    "is today's opening balance - so each Short is a new episode, not a new idea. End every Short "
    "by naming the exact question the next Short answers, and open the next Short by answering it "
    "in the first 2 seconds. That is the series: one loop, carried forward, one night at a time.\n"
    "\n"
    "RERUN CHECKLIST (60 seconds, before export): hook lands in 2 s muted? One highlight per "
    "line, money yellow? No shot over 2 s? Failure beat present? Final number held 2 s? "
    "Ending frame = opening frame?\n"
)


def main() -> None:
    text = ENTRY
    if not text.strip():
        raise SystemExit("entry must not be empty")
    if any(ord(c) < 0x20 and c not in "\n\t" for c in text):
        raise SystemExit("entry contains control characters")
    if text != text.strip() + "\n":
        raise SystemExit("entry must end with exactly one newline")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
