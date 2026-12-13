# ADMIN — Optional announced autosave

Autosave is off unless explicitly accepted. It schedules a protected CHECKPOINT on the next eligible response after notice. It is not a background service. PLAY changes no canonical files. Only a separately selected [working log](PLAY_PERSISTENCE.md) permits a short append per PLAY reply.

## Select once, preserve existing authority

Propose the standard policy during NEW_GAME on compatible hosts. An explicit request for it suffices. For a bound campaign use [RECALIBRATE](RECALIBRATE.md) and preserve accepted custom terms. Include permission and triggers under GM initiative, brief notices under Presentation and unchanged time and outgoing saves under Time and transitions.

> Autosave enabled under ADMIN/AUTOSAVE.md. Announce at 20 completed PLAY replies since verified persistence if there are unsaved changes. Warn one response before the automatic checkpoint. The player can delay, disable or save immediately. Earlier triggers require separate acceptance.

Explain manual overrides, checkpoint evidence limits and save-before-switch once. Installation alone grants nothing. Changes of cadence, trigger or threshold require agreement. This policy adds no PC, generation or review authority.

## Trigger and notice

Count completed replies resolving or portraying play since bind or verified persistence. Exclude tools, OOC-only messages and maintenance. Keep count, notice, pressure and deferral in working context. After a fresh boot recover the available count once if outstanding notes remain. Log lines alone cannot prove delivery. Keep uncertain counts uncertain. Appending resets nothing.

Wait for actual unsaved changes, including material private developments. Reading, speculation and repeating an unchanged attempt do not qualify. Only apply separately accepted early triggers.

- **Consequential state.** Significant progress or a material effect on choices, resources, obligations, relationships, knowledge, private determinations, required random results or ongoing processes. Mere activation, ordinary shopping, appointments or a roll alone need no early checkpoint.
- **Substantial scene boundary.** A meaningful transition with such progress already reached under the agreement. Never end a scene for saving.
- **Context pressure.** Standard early warning at 65% only from available telemetry or an explicit operator-reported reading. Unknown stays unknown. A reported snapshot grants no monitoring. This is a precaution, not a guarantee of available space.

Coalesce eligible triggers into one generic notice without a private reason. For example, “OOC — Checkpoint after the next play response. Say ‘delay autosave’ to postpone.”

Never warn and execute automatically in the same response. Wait for user input. An OOC acknowledgment alone requires no fictional action. For acute pressure recommend a manual save now. A verified save under high pressure handles this pressure episode until a supported lower reading or fresh boot. If pressure persists recommend full CLOSE and a fresh chat. New eligible triggers still apply.

## Execute at an administrative boundary

Require completed resolution and tool operations, not fictional safety. Preserve any pending player decision exactly. Check `RECOVERY/ACTIVE.md` before `HANDOVER/ACTIVE.md`. Recovery takes priority. An active handover freezes the source. Never save concurrently, on the receiver’s behalf or to a substitute target.

On the next eligible PLAY response after notice, finish the declaration, then invoke [ADMIN/CLOSE_CONTRACT.md](CLOSE_CONTRACT.md) CHECKPOINT once. Compile outstanding notes against available play. Preserve the complete present including active participants, private consequences, session continuity, unarchived inputs and useful preparation. No new events, awards, feedback or elapsed time follow from serialization.

Keep `archive_ref` and `evidence_through`. Create no archive body, index or ledger. Use lightweight checks for tiered review. An accepted every-save or one-off source audit uses EVIDENCE_AUDIT, which may retain a raw capture without advancing the archive. Report incomplete coverage without looping. Avoid full transcript rereads.

Only verified persistence clears pending notice, dirty state and count. Report checkpoint id, archive boundary (or none) and meaningful limitations briefly. A structural check cannot certify semantic completeness. Respect accepted report preferences.

If publication or readback fails, preserve any recovery marker and notice. Pause for recovery, reconcile completion or rollback and avoid automatic retries. If writes are unavailable, explain and use [manual export](../INSTALLATION.md#hosts-without-direct-workspace-writes). A promise or export alone establishes no save.

## Operator overrides and switching

- “Delay autosave” suspends automatic execution in this conversation until “resume autosave” or successful manual persistence, unless directed otherwise. Continue separately authorized logging. After deferral without persistence, cancel the old notice and announce again before executing.
- “Disable autosave” revokes permission immediately. Persist through RECALIBRATE. A manual CHECKPOINT or full SAVE needs no automatic warning. SAVE or bare CLOSE supersedes a pending checkpoint without ending the session. An explicit ending invokes [SESSION](SESSION.md), including feedback and full save.
- Before a planned change of model, reasoning level, host, chat or GM, the outgoing context saves and verifies first. Keep session identity, current participation and outstanding wrap-up. Use full CLOSE before discarding source or transferring control, or [SCENE_HANDOVER](SCENE_HANDOVER.md) for a scene. Disclose unarchived history for an explicit checkpoint-only switch. Respect any additional source-binding constraints.
- Reload agreement, state and relevant records. A switch cannot reset active determinations. For unplanned changes use available sources and report gaps. Do not reconstruct missing private facts or rolls. Audit exposure alone never makes incidental state permanent.

## Optional deterministic helper

`TOOLS/autosave.py` evaluates one observation supplied by a caller. The caller applies accepted triggers and supplies real readings. There is no campaign I/O, timer or telemetry access.

```sh
echo '{"enabled":true,"dirty":true,"turn":20,"turns_since_save":20}' | python -B TOOLS/autosave.py
```

This returns `warn`. With `warned_at:20` on turn 20 it returns `wait`, then `checkpoint` on turn 21. A decision proves no save. Set `context_handled` after verification during pressure and clear on a supported drop or fresh boot. Reject malformed, duplicate or ungrounded inputs. Keep diagnostic reasons private.
