# RPG OS v0.9.8 startup

Load a campaign when asked to run, resume, or set one up. Development and review requests do not start PLAY.

## Load

1. Check only `RECOVERY/ACTIVE.md`. If present, keep PLAY idle for `ADMIN/RECOVERY.md`. Before ordinary PLAY also check `HANDOVER/ACTIVE.md`. If present use `ADMIN/SCENE_HANDOVER.md` and keep source play paused. Only an explicit receiving request selects that role. Never scan histories at startup.
2. Read `OS/LAW.md`, `INSTANCE/CAMPAIGN_CONTRACT.md` and `INSTANCE/CURRENT_SAVE.md`. If unbound, route setup or load requests below. For other unbound requests report readiness without starting play. Bound campaigns continue through the remaining steps.
3. For a bound campaign verify matching campaign and module ids, positive save revision, save identity, five readable present sections and the agreement’s five sections including Play form, Form selection, Structure disclosure, Cuts and Retcon. Missing or conflicting terms need focused RECALIBRATE. Use `ADMIN/UPGRADE_V07.md` for field-only legacy saves.
4. Check `pc_record` and exactly one of `ENGINE/<engine>.md` and `ENGINE/<engine>/ENGINE.md` exist. Defer their bodies until needed. Use campaign-local paths only, ids matching ASCII `[A-Za-z0-9][A-Za-z0-9._-]*` and no traversal.
5. Read `MODULES/<module>/SETTING_BRIEF.md`. Verify identity and useful coverage. Require `safety_state` of `floor-only` or `active`. For active limits read `INSTANCE/SAFETY.md` and require actual entries. Keep POLICY and Bearing out of startup.
6. Follow the actual accepted saving policy. For `Incremental recording: write-only-log`, use [PLAY_PERSISTENCE](../ADMIN/PLAY_PERSISTENCE.md) and read outstanding notes once with `python -X utf8 -B TOOLS/play_log.py --root . read`. At first play complete LOAD’s selected initialization, and on a changed task follow [the transfer procedure](../ADMIN/INCREMENTAL_SAVE.md#transfer-to-a-new-play-task) before PLAY. Consider compiled state, actual conversation and notes together. Resolve consequential conflicts or legacy work through ADMIN. A note alone proves neither delivery nor acceptance. Reuse context thereafter.
7. Orient to Situation, Character state, Open matters, Active processes, Relevant records and Session continuity when present. Follow private pointers only as needed. Resolve material gaps before dependent play. Harmless metadata differences need no repair. Autosave requires agreement. Recover any outstanding completed-PLAY count once. Start at zero only at a compiled boundary. Keep uncertainty about counts and host telemetry explicit.

## Respond

For begin or resume use `ADMIN/SESSION.md` after loading once. Continue the recorded moment and pending declaration within accepted delegation and Cuts. Opening a chat alone advances nothing. Do not restart the scene or require a second command. A readiness check produces no fiction.

Apply LAW’s Understand → Establish → Resolve → Portray cycle to every PLAY response. Retrieve exact values, mechanics, lore and evidence on demand. Describe actual file-access limitations and use the export path in INSTALLATION when required.

## Route ordinary requests

| Request or alias | Procedure |
|---|---|
| Start a new game / NEW GAME | `ADMIN/NEW_GAME.md` |
| Use an existing module / LOAD MODULE | `ADMIN/LOAD.md` |
| Save / bare CLOSE | `ADMIN/CLOSE_CONTRACT.md` |
| End the session / save and end / END SESSION SAVE | `ADMIN/SESSION.md`: feedback or explicit skip before the full save |
| Quick present-only save / CHECKPOINT | Checkpoint section in that procedure |
| Enable/disable autosave, delay/resume a pending autosave | `ADMIN/AUTOSAVE.md`; persistent policy changes use `ADMIN/RECALIBRATE.md` |
| Enable the short write-only play log | `ADMIN/PLAY_PERSISTENCE.md`; selected setup/migration and save plans use `ADMIN/INCREMENTAL_SAVE.md` and `ADMIN/RECALIBRATE.md` |
| Hand this scene to another GM / SCENE HANDOVER | `ADMIN/SCENE_HANDOVER.md` — prepare |
| Continue from this handover | `ADMIN/SCENE_HANDOVER.md` — receive |
| Import the scene return / RETURN SCENE | `ADMIN/SCENE_HANDOVER.md` — import |
| Cancel the handover | `ADMIN/SCENE_HANDOVER.md` — cancel |
| Correct that / revise an established fact | `ADMIN/CORRECT.md` |
| Change how we play / RECALIBRATE | `ADMIN/RECALIBRATE.md` |
| Review the campaign / REVIEW | `ADMIN/REVIEW.md` |
| Upgrade this campaign | `ADMIN/UPGRADE_V08.md` — routes older formats through the existing v0.7 mapping when needed |
| Add or refine the world brief | `ADMIN/ADD_SETTING_BRIEF.md` or `ADMIN/REFINE_SETTING_BRIEF.md` |
| Check the files / VALIDATE | `ADMIN/VALIDATE.md` |
| Read an exact source section / build or use scoped search | `ADMIN/SOURCE_ACCESS.md` |
| Capture this session export / audit a save against source | `ADMIN/EVIDENCE_AUDIT.md` |

Recognize clear natural-language intent. Explicit acceptance of a displayed proposal is sufficient; a particular token is not required. Retrieve other maintenance instructions only for that task. AUDIT reports only files/actions actually observed, with uncertainty about anything not verified.
