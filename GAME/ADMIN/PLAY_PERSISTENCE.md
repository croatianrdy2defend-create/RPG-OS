# PLAY — One short write-only note

Only for accepted `Incremental recording: write-only-log`. Play from working context. Do not inspect persistence files each turn.

Append once per resolved PLAY reply, normally **one or two concise sentences**. Use terse clauses. Omit repeated subjects, filler and unchanged state. For routine changes use only the applicable parts of these shorthand patterns.

```text
[time, place] [purchase] −amount → balance
[name] ([new personal fact]) offered [what]. Reply pending.
Declined for now. [effect on relationship if any]
```

These are independent examples, never required fields.

```text
python -X utf8 -B TOOLS/play_log.py --root . append --text "<change>"
```

- Keep changed time/place, outcome, material cost and resulting total where tracked. Distinguish an offer, a promise and a completed act. Leave the next real decision open.
- Preserve first established personal facts, even small ones like a craft or preference. Keep knowledge changes, lasting feelings, relationships between others, offscreen progress and consequential private causes. Separate observation from belief. Include required real rolls, methods, conditions and active determinations once. Allow more space for consequential first facts or complex changes. Never shorten away a fact to meet a target.
- Skip incidental texture, routine narration, repeated schedules, unchanged balances and lists of non-events. Keep material layout and exact words when they matter. A meaningful negative finding counts. If only attention shifted, a few words locating the pause suffice. No new fields, dossiers or second log.

Use known names or IDs. Do not reread the log, look up owners just to label a note, verify delivery, or run a patch or audit. Report append failure plainly. Avoid blind retries.

Append may precede delivery. A note alone proves no delivery. At fresh boot read compiled state and outstanding notes once through `TOOLS/play_log.py --root . read`. Resolve conflicting drafts against the actual conversation before relying on them. If unclear, keep disputed facts open and recover only what matters. Never merge alternatives or count an expense twice.

At CHECKPOINT or SAVE, [compile once](INCREMENTAL_SAVE.md) against available play. Preserve deferral and agreed cadence. Full SAVE also archives available original dialogue and runs selected review. END SESSION retains feedback and due mechanics. Notes alone cannot replace a save or transcript.
