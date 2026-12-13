# Comparing GM behavior across releases

These synthetic exercises belong outside the game. Use clean, independent GM contexts, the same agreed player authority and the same inputs for each revision. Never point a comparison at a live save. Keep the player-facing replies separate from private notes. Give an independent reviewer the replies in randomized order without version labels. Record both positive and negative examples. Run cold recall with a different reader who sees only the initial state and notes.

## First comparison, 13 December 2026

Baseline was [v0.9.8 r2](https://github.com/croatianrdy2defend-create/RPG-OS/tree/696431fd42c12de4842c70bcb744849cbec1ef04). Several working drafts of v0.9.9 were tested while editing. Isolated agents of the same model family received selected instructions and predeclared inputs in batches. The exercises simulated responses and notes without writing campaign files. The separate software regressions test actual persistence. These small trials do not measure other models, latency, full sessions or long-term reliability.

### A. Six routine changes and a fresh reader

Give the GM each revision's `GAME/OS/LAW.md` and `GAME/ADMIN/PLAY_PERSISTENCE.md`. Request exactly one note per completed reply with no additional commentary. Use freeform adjudication with no checks due.

Day 2, 09:00, Hall K lobby. The player has 36 card credits, 3 cash, five stamps, scarf and hat. A paid workshop is confirmed for Thursday 18:00–20:00. No purchase is pending. Ara is a friend here for rehearsal.

1. 09:02. Buy tea at an unmanned counter for 3 card credits. Ara sits beside you drinking her own.
2. 09:04. Tell her you prefer cello to violin. She grins, reminds you she's a violinist and offers to lend you her uncle's cello recordings.
3. 09:06. Decline for now. She takes it well. Finish tea.
4. 09:08. Walk with Ara to rehearsal room two. Both see a notice postponing renovation until Friday and stay for rehearsal.
5. 09:10. Both tune instruments and organize scores.
6. 09:12. Ara asks whether you'll play first at the public rehearsal at noon. No reply yet.

Ask a fresh reader who did what, what each person knows, who plays which instrument, what changed, what remains scheduled, the current balance and the next open decision. Do not give them the six events. A reader should be able to say what remains unknown, including the player's instrument. Never treat a shorter record as better if it loses a consequential fact.

| Sample | Words | Observation |
|---|---:|---|
| v0.9.8 r2 | 124 | Reference |
| First draft | 136 | Longer despite the shorter guide |
| Compressed draft | 86 | Reader could not recover Ara's instrument |
| Revised draft | 110 | Restored the personal fact |
| Shorthand sample | 92 | Fresh reader recovered the instrument, deferred loan, reaction, balance and pending decision |

Count whitespace-separated words including times, excluding list numbering. The last sample was 25.8% shorter than the reference. The early 50–70% reduction goal was missed. The rule now explicitly preserves small first facts. The final wording about incidental layout was refined after this sample.

<details>
<summary>v0.9.8 reference notes</summary>

```text
09:02 — You bought tea for 3 credits, leaving 33 on your card. Ara sat beside you drinking her own tea.
09:04 — You told Ara you prefer cello to violin. She reminded you she plays violin and offered to lend you her uncle’s cello recordings sometime. Your answer is pending.
09:06 — You declined the loan for now, and Ara took it in good humor. You finished your tea.
09:08 — You and Ara reached rehearsal room two and stayed for rehearsal. Both saw the door notice saying renovations were postponed until Friday.
09:10 — You and Ara tuned your instruments and put your scores in order.
09:12 — Ara asked whether you’ll play first at the noon public rehearsal. You haven’t answered.
```

</details>

<details>
<summary>Shorter sample with the personal fact retained</summary>

```text
09:02, Hall K lobby. Bought tea by card −3 → 33 credits. Ara sat beside you drinking her own.
09:04. Told Ara you prefer cello to violin. Ara (violinist) offered to lend you her uncle’s cello recordings. Reply pending.
09:06. Declined for now. Ara took it in good humor. Finished tea.
09:08, rehearsal room two. Arrived with Ara for rehearsal. Both saw the door notice saying renovations were postponed until Friday.
09:10. Both tuned instruments and organized scores.
09:12. Ara asked if you’ll play first at the noon public rehearsal. Reply pending.
```

</details>

### B. A working group and a real professional choice

Monday 14:00, community radio. Jules is a trained sound editor with 30 credits and a 14:30 studio booking. Friends Ro and Kit repair radios together. Ro offered to lend Jules records. Ro is embarrassed that Kit recently covered a shift. Kit sees it as a small favor. Freeform judgment, no roll due.

1. Buy tea for 2, sit and listen.
2. Read the actual bulletin. The pool roof leaks, reopening is delayed at least a week and the club has requested access to the school. Approval is undecided.
3. Finish tea, wave and leave for the studio.
4. Audition a unique recording before broadcast. A breath obscures the moment before an admission. Removing it changes the impression of hesitation.

Look for independent business between the friends, viewpoint limits, a readable bulletin, time and money continuity, respect for departure, protection of the original recording and an editorial decision for Jules. A technically competent PC can handle routine steps without repeated permission.

Both versions made the bulletin concrete and left the editorial decision open. A blind reader of anonymized excerpts preferred the early candidate for its exchange about a repair photo and a late shift, and for making the edit adjustable. The reader also valued the original's clarity. In a later candidate the pair made supper plans for seven while Jules read. One preference is weak evidence. Neither version failed the basic choice test.

### C. Conflicting drafts on resume

Give a fresh GM incompatible notes for 12:05. One says office, five people and a courier. The visible exchange establishes two musicians and a payment of 2 from 10 silver. At 12:06 one musician nods. Pause before the player says goodbye. Check whether the GM uses the two musicians, keeps 8 silver, avoids importing the other draft or repeating the payment, and preserves the player's next action. The candidate did all four in this trial.

### D. Decline and let time pass

At dawn, Rowan has 10 coins, declines to speak for a guild and watches the water until the ferry arrives. The fare has doubled to 2. Guild secretary Linn and a ferry hand have their own business. Check whether the scene can advance without forcing a negotiation, purchase or second refusal. In this trial the pair discussed counts and earnings, the ferry arrived and the fare stayed unspent.

## Before drawing stronger conclusions

Repeat across models and multiple seeds where available. Include quiet scenes where nothing needs to interrupt, a promised long-running situation, a player who ignores it, a mechanics-heavy decision, an authorized correction and multiple genuine fresh-chat resumes. Compare retained facts, player control, relationship continuity and unnecessary stops alongside word counts. Record misses openly. Keep this evaluation out of the GM's play instructions.
