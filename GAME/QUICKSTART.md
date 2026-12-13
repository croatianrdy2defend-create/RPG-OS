# Quick start — v0.9.9 experimental

On compatible hosts new campaigns propose a [write-only play log](ADMIN/PLAY_PERSISTENCE.md) that appends a compact factual note after each completed PLAY response, plus announced CHECKPOINTs every 20 completed PLAY replies. Fresh boot reads compiled state and uncompiled notes once; checkpoints compile changes, and full SAVE preserves remaining source and selected review. Keep complete backups. You can disable or customize either persistence default during setup or later through recalibration.

## Prepare one campaign folder

Download the [v0.9.9 game-only ZIP](https://github.com/croatianrdy2defend-create/RPG-OS/releases/download/game-v0.9.9/RPG_OS_v0.9.9_Game.zip), extract it, and use the **RPG_OS_v0.9.9** folder as a dedicated campaign copy. Give your GM access to that folder. If you download the full repository instead, copy its **GAME** subfolder. Earlier tagged downloads retain their original builds. The public kit has no world or character and supplies Freeform. See [Installation](INSTALLATION.md), including manual export, or [Upgrade an existing campaign](ADMIN/UPGRADE_V08.md).

## Start

Say:

> Open OS/AGENTS.md. Help me start a new RPG campaign. Follow ADMIN/NEW_GAME.md, including Neutrality before worldbuilding and Campaign spirit, and use Quick start. Ask only what you need next.

Share what you want to enjoy about playing, or what mattered in a memorable scene or reference. The GM follows [Campaign spirit](ADMIN/NEW_GAME.md#campaign-spirit) to propose practical guidance in the existing agreement, reusing what you already supplied. You can refine it or leave it open to discover through play. Accepted priorities guide preparation and ordinary GM choices, and the usual end feedback can refine their application. They require no extra questionnaire or predetermined scenes and outcomes.

The same proposal covers carrying out routine you have authorized with your character's established expertise, giving chosen experiences enough substance, brief save notices, and practical responses to feedback. The GM prepares concrete people, relationships and ongoing situations suited to the accepted experience. Opportunities can have real limits and consequences; you may decline involvement, succeed, fail or enjoy a quiet interval without a forced complication. It may also permit careful reorganization of growing current records while preserving their facts and history. None of this requires another setup interview or changes an existing campaign's permissions merely by installing an update.

For the GM: read and apply [Neutrality before worldbuilding](ADMIN/NEW_GAME.md#neutrality-before-worldbuilding) before the first world, lore or opening proposal. This applies at every setup depth. The standard [session routine](ADMIN/SESSION.md) also belongs in the normal proposal: relevant preparation at begin/resume and feedback plus consolidation at an explicit ending. Examples and visual references supply no generation weights; the requested premise and supported sources govern the draft.

Provide any premise, character, rules and references you already have. The GM reuses them and proposes a playable opening, agreement and source-compatible encounter method. Before relevant behavior, individuals receive a concise personal basis beyond their occupation or attitude toward the PC, including when alone or acting out of view. Groups use specific shared history and directed relationships; feelings and knowledge need not be mutual. Existing facts constrain new authorship, while background crowds need no biographies. Details and optional generation/fallback examples are in [How RPG OS works](https://github.com/croatianrdy2defend-create/RPG-OS/blob/main/DOCS/MECHANICS.md#independent-people-and-other-agents).

Review the proposal, including any material uncertainty or practical host limitation. Clearly accept it or request changes. The GM binds the accepted material, reads it back and confirms the saved identity. Binding completes setup; the first actual play begins the first session and its preparation routine. A fresh play chat helps keep rejected setup alternatives out of play, but does not itself create a session.

If useful, select an available fallback oracle once with the agreement; the [worked explanation](https://github.com/croatianrdy2defend-create/RPG-OS/blob/main/DOCS/MECHANICS.md#random-fallback-for-unresolved-outcomes) shows its scope. Installing a helper does not change existing rules or permissions.

## Play, save and resume

In a fresh chat with the campaign folder available:

> Open OS/AGENTS.md and continue my saved campaign.

At a stopping point:

> END SESSION SAVE

Say “Save the campaign” or `SAVE` to preserve progress without ending the play session. `END SESSION SAVE` (or “Save the campaign and end the session”) stops fiction, takes your feedback or explicit skip, then performs wrap-up and saves the permitted adjustments for next time. The GM waits for your feedback reply before that save; you do not need to issue SAVE again. If you need saving immediately without further discussion, say so; unfinished feedback is identified. Wait for a verified full-save confirmation before discarding the chat; an unanswered feedback question is not that confirmation. A checkpoint preserves the complete present but creates no new exact archive evidence. A manual export becomes a workspace save only after installation and verification.

An optional [worked save-and-resume example](https://github.com/croatianrdy2defend-create/RPG-OS/blob/main/DOCS/ADMIN/PORTRAYAL_EXAMPLES.md#saving-and-resuming-an-unfinished-exchange) shows how the next choice stays pending. Retrieve it only when an illustration is useful; it supplies no setup or campaign facts.

The GM gives a short command reminder at session start and end: `SAVE`, `CHECKPOINT` (current records only), `END SESSION SAVE`, and ordinary OOC requests for corrections, pacing/rules or available commands. See [Everyday requests](COMMANDS.md).

## Standard persistence defaults

On compatible hosts the compact setup proposal includes the short write-only log and announced checkpointing by default. The log adds one compact factual note after every completed PLAY response, retaining outcomes and consequential first-established private facts or changes needed for continuity. It does not repeat dossiers, audit every turn or record private reasoning. The standard checkpoint cadence is **20 completed PLAY replies** since verified persistence, with one generic warning before the checkpoint on the following eligible response. Nothing runs unattended. With fewer tools, ask for a protected manual save or an [export](INSTALLATION.md#hosts-without-direct-workspace-writes) as appropriate. Confirm what the app can actually preserve.

You may decline either default during setup, or later say “disable autosave” / request recalibration of incremental recording. “Checkpoint now,” “save now,” “delay autosave” and “resume autosave” remain available. Additional early checkpoint triggers for consequential state, scene boundaries or supported context pressure are opt-in rather than part of the standard cadence.

Keep the current model/reasoning setting until the outgoing save is verified. The checkpoint does not preserve new exact dialogue and cannot guarantee host memory transfer. Before discarding the chat or source access, perform full CLOSE or the applicable handover. Saving or switching retains the same play session unless you also end it. See [Autosave](ADMIN/AUTOSAVE.md).

If a fresh chat reports an outstanding confirmation, keep the old conversation. Ask the GM to [inspect the last SAVE and transfer](ADMIN/INCREMENTAL_SAVE.md#transfer-to-a-new-play-task). A mixed closing reply or later play needs reconciliation. Where necessary use a separate **SAVE** on the outgoing host, then wait for its exact confirmation.

## Adjust or switch GMs

Explain a mistake or request a change in ordinary language. Changing the approach does not silently rewrite established events or people. Later deepening may add current state, but an unexplained hidden cause behind an earlier portrayal remains unresolved unless independently established through the governing source/procedure.

An existing campaign keeps its accepted generation and resolution methods after a program update. Select the encounter helper or fallback prospectively through [Recalibrate](ADMIN/RECALIBRATE.md) when desired and compatible; a diceless campaign does not acquire dice merely by installing v0.9.9.

Save with the outgoing model before changing model or reasoning strength, then give the next GM the same updated folder and have it reload. For a mid-scene transfer, say:

> Prepare a scene handover at this point.

Follow the [scene-handover procedure](ADMIN/SCENE_HANDOVER.md); keep one active continuation. For other requests see [Everyday commands](COMMANDS.md).

Play normally. If something feels wrong, a brief note and the relevant conversation/save can help diagnose it afterward. The [playtest guide](https://github.com/croatianrdy2defend-create/RPG-OS/blob/main/DOCS/ADMIN/PLAYTEST_V08.md) is optional; no trial schedule or scene-by-scene audit is required. Explore the [illustrated mechanics guide](https://github.com/croatianrdy2defend-create/RPG-OS/blob/main/DOCS/MECHANICS.md) when you want to see how the records work.

## Optional evidence checks

After normal setup, you can ask to preserve a real session export and compare a save with the session and prior records. To select a review at every full save, say so once and agree the available capture method and review scope. See [Evidence audit](ADMIN/EVIDENCE_AUDIT.md). This is optional and adds no standard setup questions. A fresh chat still resumes from the ordinary saved campaign.
