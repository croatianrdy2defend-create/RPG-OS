# ADMIN — Narrow corrections and limits

An ordinary correction such as “that was two rounds, not three” or “do not describe that on screen” is sufficient; no command phrase or special interface is required. Apply a clear genuine error correction or depiction limit immediately. A request to undo a valid accepted outcome instead follows the agreement's Retcon clause below. Do not restart unrelated play, ask the user to reauthorize a clear correction, or invent a fictional event explaining an OOC repair.

## Establish the narrow scope

Identify the actual erroneous fact, ruling, narration, stored record, or presentation boundary and the supplied correction. Preserve unrelated accepted action, choices, quantities, relationships, and evidence. Ask only when the requested replacement or the affected scope is genuinely ambiguous; do not turn every correction into agreement renegotiation.

For agent-state errors, separate what was said, what was true, what each audience knew or believed, and what remained unresolved. Correcting world truth does not automatically inform an NPC. Missing prior private state or provenance is not evidence of an unfavorable stance, nor permission to replace a favorable one. Recover the actual source or retain the narrow gap; use `OS/AGENT_STATE.md` when needed. A genuinely supported change may supersede an old orientation; independence is not a reason to freeze it.

Distinguish:

- correction of an actual factual, recording, rules, or authorship error from dissatisfaction with a valid accepted outcome or a prospective creative change;
- an OOC rewind of a valid outcome, governed by Retcon, from a fictional event or ordinary error repair;
- an operator content limit or fade/veil boundary from PC authorship, NPC behavior or fictional morality;
- a requested saved-record repair from a correction that currently exists only in chat.

Changing the accepted ongoing authority allocation or play form uses RECALIBRATE. Ordinary voice, response length, guidance, and status-display preferences belong in the agreement's Presentation section, not SAFETY; apply a clear current instruction immediately, and use RECALIBRATE for an explicitly accepted durable agreement change without requiring a special phrase. A clear immediate content limit takes effect now even if persistence is not yet requested. A change to immutable MODULE canon is a separate explicitly scoped authoring/upgrade decision, not permission to quietly rewrite MODULE here; a run-specific accepted ruling can live in CORRECTIONS.

## Retcon, error repair, and stopping

Read **Retcon:** in the accepted agreement's Player control section before undoing a valid accepted outcome. The default proposal makes OOC rewind available; an explicitly accepted ironman/no-retcon clause may exclude it. Follow the recorded scope. Do not treat a disliked fair result, risky choice, or permitted consequence as a factual error to bypass ironman. Do not silently weaken the clause. If the operator requests a different ongoing policy, use RECALIBRATE and settle the concrete scope before an outcome change.

Correct genuine errors narrowly, including wrong recorded values, incorrectly applied rules, or PC conduct the GM lacked authority to author. Ironman does not validate those errors or transfer reserved PC authorship. Preserve unaffected valid outcomes. Where it is genuinely unclear whether the request identifies an error or seeks a valid-outcome rewind, inspect the relevant accepted evidence and ask only for the missing distinction.

Stop, pause, end, and changes to permitted depiction remain available under ironman. A depiction change can omit or veil content without silently changing a valid fictional outcome. Keep those acts OOC and apply no fictional punishment. Where a requested outcome change goes beyond depiction or error repair, follow Retcon rather than treating a content limit as an unstated rewind grant. An explicitly authorized rewind remains an OOC record revision, never a new event explaining away the past.

Presentation choices do not establish universal laws of NPC conduct or fictional morality. Preserve the accepted world's established facts and NPC conduct without inventing the PC's reserved voluntary response. Do not create retrospective wrongdoing or a moral reaction merely because the operator changed presentation.

## Persist when requested or already authorized

Under the [write-only log](PLAY_PERSISTENCE.md), a clear current-play correction can be stated briefly in a later note while preserving the original. Apply the accepted correction to working state without a per-turn file audit. At ADMIN checkpoint/save, reconcile its affected consequences and compile once; a correction is not another payment, injury or fictional counter-event. A requested saved-record repair still uses this protected procedure and preserves unaffected source. Legacy journal reconciliation, if actually needed, remains ADMIN work rather than the normal play loop.

A request to correct a saved record authorizes the necessary narrow durable repair. If the correction is only to current conversation, keep it in working context and include it at the next explicit save; state its unsaved status only when material. Do not claim a limit or correction will survive fresh chat until its files are written.

For a durable correction or a rewind allowed by Retcon, use the full Save procedure in ADMIN/CLOSE_CONTRACT.md and its recovery protection. Include all accepted still-unsaved present changes so the new save does not lose unaffected play. Change only the selected current authorities actually affected, a compact CORRECTIONS entry where future use needs it, necessary routes, and new evidence. Record whether this was error repair or an authorized valid-outcome rewind. Do not replay already-saved transitions or make a counter-event to repair an accounting error.

The correction entry identifies scope, the corrected claim or ruling, its authoritative replacement/qualification, and affected source pointers when relevant. Add a compact Relevant records pointer when a fresh GM needs it. Broadly useful rules corrections remain discoverable under CORRECTIONS; do not copy the entire ruling into every record.

### Publish a correction with the write-only log

Use the [full SAVE plan](INCREMENTAL_SAVE.md#full-save-and-bounded-review) for a durable register entry. Stage the correction, affected current records and any public source annotation together. Leave the live register untouched until `close` publishes them. PLAY and CHECKPOINT cannot edit the register.

Merge this fragment into the full plan for a first entry. Replace the example values with the accepted correction, the SHA-256 of the current file bytes and the message ID from the source export.

```json
{
  "current_updates": [{
    "path": "INSTANCE/CORRECTIONS.md",
    "expected_sha256": "<current file hash>",
    "edits": [{"before": "none", "after": "### C-rounds\nCounting error in <message ID>. Two rounds elapsed."}]
  }],
  "source_dispositions": {
    "<message ID>": {
      "status": "superseded",
      "reason": "The original answer counted three rounds.",
      "correction_ref": "INSTANCE/CORRECTIONS.md#C-rounds"
    }
  }
}
```

Only the empty template's `none` may be replaced. For later entries select a unique final span as `before` and repeat it byte for byte in `after`, followed by a blank line, a new unique heading and its ruling. Keep the original line endings. A reference can point directly to an existing unique heading without a register update. Use the literal heading text after `#`.

Annotate only affected messages in the new source interval. For `partly-superseded`, add ordered, nonoverlapping `spans` such as `[{"role":"assistant","start":0,"end":10}]` using zero-based character offsets with an exclusive end in the original `user` or `assistant` text. For older archived evidence, name the original source in the new entry and preserve the archive.

When review is selected, include the register returned in the preview's `affected_owners` and its prior version. Review the proposed entry alongside the original wording, then publish the same plan with the review receipt. An interrupted save uses the same protected `finish` or `restore` operation for the register, affected records, archive and save pointer.

## Historical evidence

Keep existing evidence intact. A new full-save evidence body may include a clearly labeled accepted record correction naming the original source/heading, whether this is error repair or an authorized rewind, and what is superseded. This is documentary correction evidence, not a new fictional action. Preserve exact unaffected wording and uncertainty. Rejected or lawfully rewound material remains excluded from newly accepted fictional evidence; an old erroneous or superseded archived claim is not made current truth by being retained for provenance. A valid outcome is not marked rejected merely because a rewind was requested but excluded by the agreement.

Update affected current pointers and routing/ledger metadata where needed so later retrieval encounters the superseding correction. Do not silently replace historical dialogue, erase an old archive folder, or rewrite unrelated scenes. When the original source is unavailable, identify that limit rather than manufacturing an exact quotation.

## Durable operator limits

Apply new or changed limits immediately in chat. When the user requests/authorizes saving them, protect SAFETY, CURRENT_SAVE and other affected save paths through recovery. Place real accepted sentences under Hard no or Fade / veil, preserving unrelated limits and noting a module origin when applicable. Do not silently remove a stronger existing limit or infer a weakening from genre or fictional behavior.

Set CURRENT_SAVE safety_state to `active` exactly when a real accepted entry remains; otherwise use `floor-only`. Publish the matching save last and verify both records. No new fictional time or event follows from changing a limit. Keep OOC administrative responses separate from NPC reactions and campaign facts.

## Result

Briefly identify the correction and whether it is applied only in this chat or successfully saved with the new save id. Keep any source gap or unresolved scope honest. On interrupted writes retain the active marker and follow ADMIN/RECOVERY.md; no partial correction is a successful save, and no automatic rollback is claimed.

## Findings from an evidence audit

An auditor supplies evidence and a proposed correction; its report alone grants no write authority. Apply an already authorized narrow correction without asking for the same approval again. Separate evidentiary clarity from consequence containment: an unambiguous replacement that would change an already resolved survival, deadline, payment-dependent decision or other outcome still needs the applicable player decision under the agreement. Uncertain values remain unresolved. Preserve source, scope, affected dependencies and the superseding correction; use the same protected operation as any other saved repair. See `ADMIN/EVIDENCE_AUDIT.md`.
