#!/usr/bin/env python3
"""Self-contained structural regression tests; no model calls or live campaign writes.

Fixtures are generated in .work/test_validate and removed after each test.
Run sequentially, not during a validator scan of their parent workspace.
Run: python -B TOOLS/test_validate.py
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("rpg_os_validator", HERE / "validate.py")
assert SPEC and SPEC.loader
validate = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = validate
SPEC.loader.exec_module(validate)


def record(title: str, values: dict[str, str], sections: dict[str, str], front: str = "") -> str:
    metadata = "\n".join(f"| {key} | {value} |" for key, value in values.items())
    bodies = "\n\n".join(f"## {name}\n\n{body}" for name, body in sections.items())
    return f"{front}# {title}\n\n| Field | Value |\n|---|---|\n{metadata}\n\n{bodies}\n"


class StructuralValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture_parent = HERE.parent / ".work" / "test_validate"
        self.fixture_parent.mkdir(parents=True, exist_ok=True)
        self.root = Path(tempfile.mkdtemp(prefix="case-", dir=self.fixture_parent))
        self.addCleanup(self.remove_fixture)
        for relative in validate.REQUIRED_FILES:
            self.write(relative, "# Synthetic fixture document\n\nFor structural regression only.\n")
        for relative, text in validate.EMPTY_INSTANCE_TEMPLATES.items():
            self.write(relative, text)
        # Identity validation compares exact executing/target bytes, including
        # checkout line endings. A text copy can silently normalize CRLF.
        shutil.copyfile(HERE / "validate.py", self.root / "TOOLS/validate.py")
        self.write("TOOLS/test_validate.py", Path(__file__).read_text(encoding="utf-8"))
        self.write("ENGINE/freeform.md", "---\nid: freeform\nclass: engine\ncharacter_build_support: no-mechanical-sheet\n---\n# Freeform\n\nResolve declared intent using accepted fictional stakes.\n")
        self.write("ARCHIVE/_SCHEMA.md", "---\narchive_schema: hierarchical-scene-v1\n---\n# Archive\n\nAccepted evidence only.\n")
        self.write("ARCHIVE/INDEX.md", "---\narchive_schema: hierarchical-scene-v1\n---\n# Archive index\n\n| save_id | commit_kind | session | span | place | route_terms | notes | folder | session_index | event_heading |\n|---|---|---|---|---|---|---|---|---|---|\n")
        self.write("INSTANCE/SAFETY.md", "# SAFETY\n\nHard no:\n\nFade / veil:\n")
        self.save = {field: "none" for field in validate.CURRENT_SAVE_FIELDS}
        self.save.update(engine="unbound", module="unbound", save_rev="0", commit_kind="unbound", safety_state="floor-only")
        self.save_sections = {name: "none" for name in validate.SAVE_SECTIONS}
        self.contract = dict(campaign_id="none", contract_id="none", contract_rev="0", contract_parent="none", status="unbound", module="unbound")
        self.contract_sections = {name: "none" for name in validate.CONTRACT_SECTIONS}
        self.flush()

    def remove_fixture(self) -> None:
        # Verify resolved deletion stays under this task's fixture directory.
        resolved = self.root.resolve()
        boundary = self.fixture_parent.resolve()
        if resolved.parent != boundary or not resolved.name.startswith("case-"):
            raise RuntimeError("refusing cleanup outside the isolated fixture directory")
        shutil.rmtree(resolved)

    def write(self, relative: str, text: str) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")

    def read(self, relative: str) -> str:
        return (self.root / relative).read_text(encoding="utf-8")

    def flush(self) -> None:
        save_front = "---\nid: instance.current_save\nclass: live-checkpoint\ntemperature: resident\n---\n\n"
        self.write("INSTANCE/CURRENT_SAVE.md", record("CURRENT_SAVE", self.save, self.save_sections, save_front))
        front = "---\nid: instance.campaign_contract\nclass: campaign-contract\ntemperature: resident\n---\n\n"
        self.write("INSTANCE/CAMPAIGN_CONTRACT.md", record("CAMPAIGN_CONTRACT", self.contract, self.contract_sections, front))

    def bind(self) -> None:
        self.save.update(engine="freeform", module="brine", pc_record="INSTANCE/CHAR/PC.md", campaign_id="brine-01", save_id="save-01", save_rev="1", commit_kind="bind", datetime="Third tide", place="Tidal observatory")
        self.save_sections.update({
            "Situation": "Opening scene. The collective observes the rising water; no action declared and no unresolved choice.",
            "Character state": "The player controls the coral collective Iri. Its outer fronds are intact.",
            "Open matters": "none", "Active processes": "none", "Relevant records": "Profile: `INSTANCE/CHAR/PC.md`.",
        })
        self.contract.update(campaign_id="brine-01", contract_id="agreement-01", contract_rev="1", status="accepted", module="brine")
        self.contract_sections.update({
            "Campaign promise": "Play form: Quiet emergent exploration in an original tidal world; no imported franchise lore.",
            "Player control": "Player chooses Iri's voluntary conduct and commitments. No routine authorship delegated.\n\nRetcon: OOC rewind is available; stopping, ending, presentation changes and correction of genuine errors remain distinct.",
            "GM initiative": "GM portrays the world and NPCs, resolves live processes, and may invent ordinary compatible texture.\n\nForm selection: The operator accepts the stated form; selection is not delegated.",
            "Time and transitions": "Carry declared sequences until a meaningful new choice.\n\nCuts: Lived continuity; compress declared or explicitly delegated routine only. No cinematic jumps are granted.",
            "Presentation": "Clear sensory prose with brief public status. Optional guidance in ordinary prose.\n\nStructure disclosure: General form is known, plot details stay hidden; do not repeatedly explain structure.",
        })
        self.flush()
        self.write("MODULES/brine/MODULE.md", "---\nid: brine\ntitle: Brine Observatory\nengine: freeform\n---\n# Brine\n\n## Capabilities\n\nnone\n")
        self.write("MODULES/brine/SETTING_BRIEF.md", "---\nid: brine.setting_brief\nclass: setting-brief\n---\n# Setting brief\n\n## World identity\n\nAn original world of tidal observatories and collective coral people.\n\n## What is ordinary\n\nScent and water movement carry conversation; persons vary independently of reef.\n\n## Available depth\n\nOrdinary open texture may be invented; no detailed cold authority is installed.\n")
        pc = "# Iri\n\nA player-controlled coral collective with intact fronds. Further biography is unspecified.\n"
        self.write("MODULES/brine/CHAR/PC.md", pc)
        self.write("INSTANCE/CHAR/PC.md", pc)
        t0 = dict(self.save)
        t0.update(campaign_id="none", save_id="none", save_rev="0", save_parent="none", commit_kind="unbound", archive_ref="none", evidence_through="none")
        self.write("MODULES/brine/T0_SAVE.md", record("T0_SAVE", t0, self.save_sections))

    def archive_close(self) -> None:
        self.save.update(save_id="save-02", save_rev="2", save_parent="save-01", commit_kind="close", archive_ref="sessions/save-02", evidence_through="save-02")
        self.flush()
        self.write("ARCHIVE/INDEX.md", self.read("ARCHIVE/INDEX.md") + "| save-02 | close | Tidal observation | Third tide | Observatory | Iri, tide | none | sessions/save-02 | sessions/save-02/INDEX.md | |\n")
        self.write("ARCHIVE/sessions/save-02/INDEX.md", "# Session index\n\n## R-save-02-observation\nFile: episode.md\nEvidence: E-save-02-observation\nTime: Third tide\nPeople: Iri\nPlaces: Observatory\nTopics: Tide\nNotable:\n- The player chose to observe the tidal marker.\n")
        self.write("ARCHIVE/sessions/save-02/episode.md", "# Episode\n\n## E-save-02-observation\n\nThe player declared observation of the tide. The GM described the marker rising.\n\nExact complete transcript is unavailable; this records only the available accepted exchange.\n")

    def check(self) -> validate.Validator:
        snapshot, _digest = validate.snapshot_tree(self.root)
        checker = validate.Validator(self.root)
        checker.run(snapshot)
        return checker

    def assert_valid(self) -> validate.Validator:
        checker = self.check()
        failures = [item for item in checker.findings if item.severity in {"ERROR", "INCOMPLETE"}]
        self.assertEqual([], failures)
        return checker

    def assert_code(self, code: str, severity: str = "ERROR") -> None:
        findings = self.check().findings
        self.assertTrue(any(item.code == code and item.severity == severity for item in findings), findings)

    def run_report(self, module=validate) -> tuple[int, dict]:
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = module.main(["--root", str(self.root), "--json"])
        return code, json.loads(output.getvalue())

    def replace_clause(self, label: str, replacement: str) -> str:
        section = validate.CONTRACT_CLAUSES[label]
        lines = self.contract_sections[section].splitlines()
        original = next(line for line in lines if line.startswith(label + ":"))
        self.contract_sections[section] = "\n".join(replacement if line == original else line for line in lines)
        return original

    def remove_recorded_empty_directories(self, records: list[tuple[str, bool, bool]]) -> list[str]:
        """Fixture-only simulation of the documented manual recovery step.

        Records hold exact path, recorded preexistence, and verified creation
        by this operation. This is not a runtime recovery implementation or
        proof a model follows it.
        """
        removed: list[str] = []
        for relative, preexisting, created_by_operation in sorted(records, key=lambda item: len(Path(item[0]).parts), reverse=True):
            if preexisting or not created_by_operation:
                continue
            pure = Path(relative)
            if not pure.parts or pure.drive or pure.is_absolute() or "\\" in relative or any(part in {".", ".."} for part in pure.parts):
                raise ValueError("unsafe recorded directory")
            target = self.root / pure
            resolved = target.resolve()
            resolved.relative_to(self.root.resolve())
            if resolved == self.root.resolve() or pure.parts[0].casefold() == "recovery":
                raise ValueError("recovery material and workspace root are protected")
            probe = target
            while probe != self.root:
                if probe.is_symlink():
                    raise ValueError("symlink directory route is protected")
                probe = probe.parent
            if target.is_dir() and not any(target.iterdir()):
                target.rmdir()  # Nonrecursive: unexpected content prevents removal.
                removed.append(relative)
        return removed

    def test_required_clause_omissions(self) -> None:
        self.bind()
        accepted = dict(self.contract_sections)
        for label in validate.CONTRACT_CLAUSES:
            with self.subTest(clause=label):
                self.contract_sections = dict(accepted)
                self.replace_clause(label, "")
                self.flush()
                self.assert_code("CONTRACT_CLAUSE_MISSING")

    def test_clause_in_wrong_section_is_rejected(self) -> None:
        self.bind()
        accepted = dict(self.contract_sections)
        for label, intended in validate.CONTRACT_CLAUSES.items():
            with self.subTest(clause=label):
                self.contract_sections = dict(accepted)
                clause = self.replace_clause(label, "")
                other = next(section for section in validate.CONTRACT_SECTIONS if section != intended)
                self.contract_sections[other] += "\n\n" + clause
                self.flush()
                self.assert_code("CONTRACT_CLAUSE_SECTION")

    def test_clause_duplicates_are_rejected(self) -> None:
        self.bind()
        accepted = dict(self.contract_sections)
        for label, section in validate.CONTRACT_CLAUSES.items():
            with self.subTest(clause=label):
                self.contract_sections = dict(accepted)
                clause = next(line for line in accepted[section].splitlines() if line.startswith(label + ":"))
                self.contract_sections[section] += "\n\n- " + clause
                self.flush()
                self.assert_code("CONTRACT_CLAUSE_DUPLICATE")

    def test_clause_placeholders_and_blank_values_are_rejected(self) -> None:
        self.bind()
        accepted = dict(self.contract_sections)
        for label in validate.CONTRACT_CLAUSES:
            for placeholder in ("", "none", "TBD", "<accepted wording>", "[]"):
                with self.subTest(clause=label, value=placeholder):
                    self.contract_sections = dict(accepted)
                    self.replace_clause(label, label + ": " + placeholder)
                    self.flush()
                    self.assert_code("CONTRACT_CLAUSE_EMPTY")

    def test_clause_bullets_and_free_text_are_accepted_without_enums(self) -> None:
        self.bind()
        for label in validate.CONTRACT_CLAUSES:
            self.replace_clause(label, "- " + label + ": A custom accepted arrangement described in ordinary language.")
        self.flush()
        self.assert_valid()  # This certifies structure, not the wording's adequacy.

    def test_required_clause_cannot_hide_in_code_comment_or_quote(self) -> None:
        self.bind()
        original = self.replace_clause("Retcon", "")
        self.contract_sections["Player control"] += "\n\n```text\n" + original + "\n```\n<!-- " + original + " -->\n> " + original
        self.flush()
        self.assert_code("CONTRACT_CLAUSE_MISSING")

    def test_clause_outside_section_is_not_accepted(self) -> None:
        self.bind()
        original = self.replace_clause("Cuts", "")
        self.flush()
        text = self.read("INSTANCE/CAMPAIGN_CONTRACT.md")
        self.write("INSTANCE/CAMPAIGN_CONTRACT.md", text.replace("# CAMPAIGN_CONTRACT\n", "# CAMPAIGN_CONTRACT\n\n" + original + "\n"))
        self.assert_code("CONTRACT_CLAUSE_SECTION")

    def test_clean_unbound(self) -> None:
        self.assert_valid()

    def write_only_initial_bind(self) -> None:
        self.bind()
        self.contract_sections['GM initiative'] += '\n\nIncremental recording: write-only-log'
        self.save_sections['Session continuity'] = 'none'
        self.flush()

    def initialize_write_only_head(self) -> None:
        self.write_only_initial_bind()
        # Validate through the real helper using exact matching runtime bytes.
        shutil.copyfile(HERE / 'persistence.py', self.root / 'TOOLS/persistence.py')
        spec = importlib.util.spec_from_file_location('rpg_initial_bind_helper', HERE / 'persistence.py')
        assert spec and spec.loader
        helper = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(helper)
        helper.initialize(self.root, 'synthetic-first-play-task')

    def test_write_only_initial_bind_defers_initialization_without_writes(self) -> None:
        self.write_only_initial_bind()
        before, _ = validate.snapshot_tree(self.root)
        checker = self.assert_valid()
        self.assertEqual(checker.metrics['incremental_persistence']['status'],
                         'awaiting-first-play-initialization')
        self.assertTrue(any(item.code == 'JOURNAL_INITIALIZATION_DEFERRED' and item.severity == 'INFO'
                            for item in checker.findings))
        after, _ = validate.snapshot_tree(self.root)
        self.assertEqual(before, after)
        self.assertFalse((self.root / 'INSTANCE/JOURNAL').exists())
        self.assertFalse((self.root / 'INSTANCE/PLAY_LOG.jsonl').exists())

    def test_initial_bind_existing_log_never_masquerades_as_uninitialized(self) -> None:
        self.write_only_initial_bind()
        path = self.root / 'INSTANCE/PLAY_LOG.jsonl'
        for content in (b'', b'{"id":"partial', b'{"id":"old","text":"Retained history"}\n'):
            with self.subTest(content=content):
                path.write_bytes(content)
                self.assert_code('JOURNAL_MISSING')
                self.assertEqual(path.read_bytes(), content)
                self.assertFalse(any(item.code == 'JOURNAL_INITIALIZATION_DEFERRED'
                                     for item in self.check().findings))

    def test_initial_bind_orphan_journal_directory_requires_recovery(self) -> None:
        self.write_only_initial_bind()
        journal = self.root / 'INSTANCE/JOURNAL'
        journal.mkdir()
        self.assert_code('JOURNAL_MISSING')
        self.write('INSTANCE/JOURNAL/batches/orphan.json', '{"preserved":"history"}\n')
        self.assert_code('JOURNAL_MISSING')

    def test_missing_journal_is_not_deferred_after_recorded_progress(self) -> None:
        cases = ('legacy-policy', 'legacy-session-absence', 'session-started', 'compiled-cursor',
                 'journal-cursor', 'checkpoint', 'archive')
        for case in cases:
            with self.subTest(case=case):
                self.write_only_initial_bind()
                if case == 'legacy-policy':
                    self.contract_sections['GM initiative'] += '\n\nIncremental persistence: enabled'
                elif case == 'legacy-session-absence':
                    del self.save_sections['Session continuity']
                elif case == 'session-started':
                    self.save_sections['Session continuity'] = self.session_body()
                elif case == 'compiled-cursor':
                    self.save['play_log_through'] = '0'
                elif case == 'journal-cursor':
                    self.save['journal_through'] = '0'
                elif case == 'checkpoint':
                    self.save.update(commit_kind='checkpoint', save_rev='2', save_parent='save-01', save_id='save-02')
                elif case == 'archive':
                    self.archive_close()
                self.flush()
                self.assert_code('JOURNAL_MISSING')
                self.assertFalse(any(item.code == 'JOURNAL_INITIALIZATION_DEFERRED'
                                     for item in self.check().findings))
                self.save.pop('play_log_through', None)
                self.save.pop('journal_through', None)

    def test_initial_write_only_head_validates_then_reports_uncompiled_notes(self) -> None:
        self.initialize_write_only_head()
        checker = self.assert_valid()
        self.assertEqual(checker.metrics['incremental_persistence']['recording'], 'write-only-log')
        self.assertFalse(any(item.code == 'JOURNAL_INITIALIZATION_DEFERRED' for item in checker.findings))
        self.write('INSTANCE/PLAY_LOG.jsonl', json.dumps({'id': 'a' * 32, 'text': 'Synthetic accepted progress.'}) + '\n')
        self.assert_code('PLAY_LOG_UNCOMPILED', 'INCOMPLETE')

    def test_initial_write_only_head_rejects_foreign_identity_and_legacy_mode(self) -> None:
        self.initialize_write_only_head()
        path = self.root / 'INSTANCE/JOURNAL/HEAD.json'
        original = json.loads(path.read_bytes())
        for key, value in (('campaign_id', 'other-campaign'), ('base_save_id', 'other-save')):
            with self.subTest(field=key):
                path.write_text(json.dumps(dict(original, **{key: value})), encoding='utf-8')
                self.assert_code('JOURNAL_INVALID')
        legacy = dict(original, schema='rpg-journal-v1', mode='foreground-confirmation')
        del legacy['recording']
        path.write_text(json.dumps(legacy), encoding='utf-8')
        self.assert_code('JOURNAL_INITIAL_MODE')

    def session_body(self, **changes: str) -> str:
        values = dict(session_id="play-session-01", phase="active", opening_save="save-01", feedback="not-due")
        values.update(changes)
        return "| Session item | Value |\n|---|---|\n" + "\n".join(f"| {key} | {value} |" for key, value in values.items())

    def start_saved_session(self, **changes: str) -> None:
        self.bind()
        self.archive_close()
        self.save_sections["Session continuity"] = self.session_body(**changes)
        self.flush()

    def prep_body(self, **changes: str) -> str:
        values = dict(campaign_id="brine-01", base_save_id="save-02", base_contract_id="agreement-01")
        values.update(changes)
        rows = "\n".join(f"| {key} | {value} |" for key, value in values.items())
        return ("---\nid: instance.preparation\nclass: campaign-preparation\ntemperature: cold\n---\n\n# PREP\n\n"
                "Derivative notes, not authority.\n\n| Preparation basis | Value |\n|---|---|\n" + rows +
                "\n\n## Conditional preparation\n\nRecheck the relevant actual conditions in `INSTANCE/NOW.md` before using this possibility.\n")

    def test_session_absence_and_explicit_unstarted_are_distinct(self) -> None:
        self.assertEqual(self.assert_valid().metrics["session_continuity"], "legacy/unrecorded")
        self.save_sections["Session continuity"] = "none"
        self.flush()
        self.assertEqual(self.assert_valid().metrics["session_continuity"], "not-started")
        self.bind()
        self.assert_valid()

    def test_session_metadata_contract_unchanged_and_missing_preparation_valid(self) -> None:
        self.start_saved_session()
        checker = self.assert_valid()
        self.assertEqual(checker.metrics["session_id"], "play-session-01")
        self.assertEqual(checker.metrics["preparation_status"], "absent (optional)")
        self.assertEqual(len(validate.CURRENT_SAVE_FIELDS), 13)
        self.assertEqual(len(validate.SAVE_SECTIONS), 5)

    def test_valid_session_phase_and_feedback_combinations(self) -> None:
        self.start_saved_session()
        for phase in ("active", "closing", "ended"):
            for feedback in ("not-due", "pending", "received", "declined", "not-provided"):
                if phase != "active" and feedback == "not-due":
                    continue
                with self.subTest(phase=phase, feedback=feedback):
                    self.save_sections["Session continuity"] = self.session_body(phase=phase, feedback=feedback, opening_save="unknown")
                    self.flush()
                    self.assert_valid()

    def test_closing_and_ended_cannot_skip_feedback_with_not_due(self) -> None:
        self.start_saved_session()
        for phase in ("closing", "ended"):
            with self.subTest(phase=phase):
                self.save_sections["Session continuity"] = self.session_body(phase=phase, feedback="not-due")
                self.flush()
                self.assert_code("SESSION_FEEDBACK_DUE")

    def test_session_identity_survives_checkpoint_and_full_save_lineage(self) -> None:
        self.start_saved_session(phase="closing", feedback="pending")
        before = self.save_sections["Session continuity"]
        self.save.update(save_id="save-03", save_rev="3", save_parent="save-02", commit_kind="checkpoint")
        self.flush()
        checker = self.assert_valid()
        self.assertEqual(checker.metrics["session_id"], "play-session-01")
        self.assertEqual(self.save_sections["Session continuity"], before)
        self.assertEqual(checker.current["evidence_through"], "save-02")

    def test_session_initial_records_cannot_hold_played_state(self) -> None:
        self.save_sections["Session continuity"] = self.session_body()
        self.flush()
        self.assert_code("SESSION_INITIAL_CONTENT")
        self.bind()
        self.assert_code("SESSION_INITIAL_CONTENT")
        self.save_sections["Session continuity"] = "none"
        self.flush()
        findings = self.check().findings
        self.assertTrue(any(item.code == "SESSION_INITIAL_CONTENT" and item.path == "MODULES/brine/T0_SAVE.md" for item in findings), findings)

    def test_session_invalid_values_and_blank_fields_fail(self) -> None:
        self.start_saved_session()
        for field, value, code in (
            ("session_id", "../other", "SESSION_ID_FORMAT"),
            ("session_id", "none", "SESSION_ID_FORMAT"),
            ("session_id", "", "SESSION_EMPTY_FIELD"),
            ("phase", "saved", "SESSION_PHASE"),
            ("opening_save", "none", "SESSION_OPENING_SAVE"),
            ("feedback", "satisfied", "SESSION_FEEDBACK"),
        ):
            with self.subTest(field=field, value=value):
                self.save_sections["Session continuity"] = self.session_body(**{field: value})
                self.flush()
                self.assert_code(code)

    def test_session_duplicate_unknown_and_shadow_rows_fail(self) -> None:
        self.start_saved_session()
        for suffix, code in (
            ("\n| phase | ended |", "SESSION_DUPLICATE_FIELD"),
            ("\n| award | 10 |", "SESSION_UNKNOWN_FIELD"),
            ("\n\n| phase | ended |", "SESSION_TABLE_SHADOW_ROW"),
            ("\n\n" + self.session_body(), "SESSION_TABLE_DUPLICATE"),
        ):
            with self.subTest(code=code):
                self.save_sections["Session continuity"] = self.session_body() + suffix
                self.flush()
                self.assert_code(code)

    def test_session_duplicate_heading_and_misplaced_table_fail(self) -> None:
        self.start_saved_session()
        original = self.read("INSTANCE/CURRENT_SAVE.md")
        self.write("INSTANCE/CURRENT_SAVE.md", original + "\n## Session continuity\n\nnone\n")
        self.assert_code("SESSION_SECTION_COUNT")
        self.save_sections.pop("Session continuity")
        self.save_sections["Relevant records"] += "\n\n" + self.session_body()
        self.flush()
        self.assert_code("SESSION_TABLE_SCOPE")

    def test_session_outer_pipeless_tables_cannot_hide_control_scope(self) -> None:
        self.start_saved_session()
        outer_pipeless = "\n".join(line.strip().strip("|").strip() for line in self.session_body().splitlines())
        self.save_sections.pop("Session continuity")
        self.save_sections["Relevant records"] += "\n\n" + outer_pipeless
        self.flush()
        self.assert_code("SESSION_TABLE_SCOPE")
        self.save_sections["Relevant records"] = "Profile: `INSTANCE/CHAR/PC.md`."
        self.save_sections["Session continuity"] = outer_pipeless + "\n\n" + self.session_body()
        self.flush()
        self.assert_code("SESSION_TABLE_NONCANONICAL")

    def test_session_control_rows_cannot_precede_the_authoritative_table(self) -> None:
        self.start_saved_session()
        self.save_sections["Session continuity"] = "| phase | ended |\n\n" + self.session_body()
        self.flush()
        self.assert_code("SESSION_TABLE_SHADOW_ROW")

    def test_session_comments_and_fences_do_not_supply_fields(self) -> None:
        self.start_saved_session()
        missing = self.session_body().replace("| feedback | not-due |", "")
        for fake in ("<!-- | feedback | received | -->", "```markdown\n| feedback | received |\n```"):
            with self.subTest(fake=fake):
                self.save_sections["Session continuity"] = missing + "\n" + fake
                self.flush()
                self.assert_code("SESSION_MISSING_FIELD")
        for fake in ("<!--\n" + self.session_body() + "\n-->", "```markdown\n" + self.session_body() + "\n```"):
            with self.subTest(fake=fake):
                self.save_sections["Session continuity"] = fake
                self.flush()
                self.assert_code("SESSION_TABLE_MISSING")

    def test_session_existing_outstanding_routes_are_checked(self) -> None:
        self.start_saved_session(phase="ended", feedback="received")
        self.save_sections["Session continuity"] += "\n\nEarlier feedback for play-session-00: `ARCHIVE/sessions/save-02/episode.md#E-save-02-observation`."
        self.flush()
        self.assert_valid()
        self.save_sections["Session continuity"] += "\nPending source: `INSTANCE/missing.md`."
        self.flush()
        self.assert_code("SAVE_RECORD_MISSING")

    def test_preparation_optional_valid_stale_and_foreign_bases(self) -> None:
        self.start_saved_session()
        self.write("INSTANCE/PREP.md", self.prep_body())
        self.assert_valid()
        self.write("INSTANCE/PREP.md", self.prep_body(base_save_id="save-01"))
        self.assert_valid()
        self.assert_code("PREP_STALE_BASE", "WARNING")
        self.write("INSTANCE/PREP.md", self.prep_body(campaign_id="other-campaign"))
        self.assert_valid()
        self.assert_code("PREP_FOREIGN_CAMPAIGN", "WARNING")

    def test_preparation_basis_does_not_change_when_current_save_changes(self) -> None:
        self.start_saved_session()
        self.write("INSTANCE/PREP.md", self.prep_body())
        before = (self.root / "INSTANCE/PREP.md").read_bytes()
        self.save.update(save_id="save-03", save_rev="3", save_parent="save-02", commit_kind="checkpoint")
        self.flush()
        self.assert_valid()
        self.assert_code("PREP_STALE_BASE", "WARNING")
        self.assertEqual((self.root / "INSTANCE/PREP.md").read_bytes(), before)

    def test_preparation_malformed_or_unreadable_is_nonfatal(self) -> None:
        self.start_saved_session()
        self.write("INSTANCE/PREP.md", "# Unusable derivative note\n\n```\n| Preparation basis | Value |\n|---|---|\n| campaign_id | brine-01 |\n```\n")
        self.assert_valid()
        self.assert_code("PREP_TABLE_MISSING", "WARNING")
        (self.root / "INSTANCE/PREP.md").write_bytes(b"\xff\xfe")
        self.assert_valid()
        self.assert_code("PREP_READ", "WARNING")

    def test_preparation_basis_duplicates_and_hidden_fields_warn(self) -> None:
        self.start_saved_session()
        duplicate = self.prep_body().replace("| base_save_id | save-02 |", "| base_save_id | save-02 |\n| base_save_id | save-01 |")
        self.write("INSTANCE/PREP.md", duplicate)
        self.assert_valid()
        self.assert_code("PREP_DUPLICATE_FIELD", "WARNING")
        hidden = self.prep_body().replace("| base_contract_id | agreement-01 |", "<!-- | base_contract_id | agreement-01 | -->")
        self.write("INSTANCE/PREP.md", hidden)
        self.assert_valid()
        self.assert_code("PREP_MISSING_FIELD", "WARNING")
        self.write("INSTANCE/PREP.md", self.prep_body() + "\n| Preparation basis | Value |\n|---|---|\n| campaign_id | other |\n")
        self.assert_valid()
        self.assert_code("PREP_TABLE_SCOPE", "WARNING")

    def test_preparation_unsafe_paths_fail_but_missing_sources_warn(self) -> None:
        self.start_saved_session()
        for route in ("../outside.md", "C:/outside.md", "INSTANCE/../outside.md"):
            with self.subTest(route=route):
                self.write("INSTANCE/PREP.md", self.prep_body() + f"\nSource: `{route}`.\n")
                self.assert_code("PREP_SOURCE_PATH")
        self.write("INSTANCE/PREP.md", self.prep_body() + "\nSource: `INSTANCE/missing.md`.\n")
        self.assert_valid()
        self.assert_code("PREP_SOURCE_MISSING", "WARNING")

    def test_preparation_and_candidates_cannot_hide_in_initial_instance(self) -> None:
        self.write("INSTANCE/PREP.md", self.prep_body())
        self.assert_code("INSTANCE_INITIAL_CONTENT")
        self.bind()
        self.assert_code("INSTANCE_INITIAL_CONTENT")
        self.archive_close()
        self.write("INSTANCE/PREP.candidate.md", self.prep_body())
        self.assert_code("PREP_STALE_CANDIDATE")

    def test_preparation_symlink_and_broken_source_symlink_remain_errors(self) -> None:
        self.start_saved_session()
        linked_source = self.root / "INSTANCE/linked-source.md"
        try:
            linked_source.symlink_to(self.root / "INSTANCE/absent-target.md")
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"host cannot create test symlinks: {exc}")
        self.write("INSTANCE/PREP.md", self.prep_body() + "\nSource: `INSTANCE/linked-source.md`.\n")
        self.assert_code("PREP_SOURCE_PATH")
        (self.root / "INSTANCE/PREP.md").unlink()
        (self.root / "INSTANCE/PREP.md").symlink_to(self.root / "INSTANCE/NOW.md")
        self.assert_code("PATH_SYMLINK")

    def test_bound_without_policy_bearing_or_ledgers(self) -> None:
        self.bind()
        self.assert_valid()

    def test_full_save_and_checkpoint_keep_evidence(self) -> None:
        self.bind()
        self.archive_close()
        self.assert_valid()
        self.save.update(save_id="save-03", save_rev="3", save_parent="save-02", commit_kind="checkpoint")
        self.flush()
        self.assert_valid()

    def test_checkpoint_cannot_clear_existing_evidence_boundary(self) -> None:
        self.bind()
        self.archive_close()
        self.save.update(save_id="save-03", save_rev="3", save_parent="save-02", commit_kind="checkpoint", archive_ref="none", evidence_through="none")
        self.flush()
        self.assert_code("ARCHIVE_CHECKPOINT_LOST_BOUNDARY")

    def test_checkpoint_cannot_claim_its_own_archived_evidence(self) -> None:
        self.bind()
        self.archive_close()
        self.save.update(save_id="save-03", save_rev="3", save_parent="save-02", commit_kind="checkpoint", evidence_through="save-03")
        self.flush()
        self.assert_code("SAVE_CHECKPOINT_EVIDENCE")

    def test_evidence_boundary_cannot_point_at_other_folder(self) -> None:
        self.bind()
        self.archive_close()
        self.save["archive_ref"] = "sessions/another-save"
        self.flush()
        self.assert_code("ARCHIVE_EVIDENCE_FOLDER")

    def test_agreement_identity_mismatch(self) -> None:
        self.bind()
        self.contract["campaign_id"] = "another-campaign"
        self.flush()
        self.assert_code("CONTRACT_BINDING_MISMATCH")

    def test_required_save_and_agreement_sections(self) -> None:
        self.bind()
        del self.save_sections["Active processes"]
        del self.contract_sections["Player control"]
        self.flush()
        self.assert_code("SAVE_SECTION_COUNT")
        self.assert_code("CONTRACT_SECTION_COUNT")

    def test_metadata_extensions_warn_without_rejecting(self) -> None:
        self.bind()
        self.save["operator_note"] = "An optional local label"
        self.contract["display_name"] = "Tides"
        self.flush()
        self.assert_valid()
        self.assert_code("SAVE_UNKNOWN_FIELD", "WARNING")
        self.assert_code("CONTRACT_UNKNOWN_FIELD", "WARNING")

    def test_duplicate_metadata_is_still_rejected(self) -> None:
        self.bind()
        text = self.read("INSTANCE/CURRENT_SAVE.md").replace("| save_rev | 1 |", "| save_rev | 1 |\n| save_rev | 2 |")
        self.write("INSTANCE/CURRENT_SAVE.md", text)
        self.assert_code("SAVE_DUPLICATE_FIELD")

    def test_control_metadata_cannot_hide_in_section_table(self) -> None:
        self.bind()
        self.save_sections["Relevant records"] += "\n\n| Field | Value |\n|---|---|\n| save_id | competing-save |"
        self.flush()
        self.assert_code("SAVE_SHADOW_METADATA")

    def test_legacy_format_requires_explicit_upgrade(self) -> None:
        self.bind()
        del self.save["evidence_through"]
        self.save["immediate_scene"] = "Tidal observatory"
        self.save_sections.clear()
        self.contract["campaign_promise"] = "Quiet exploration"
        self.contract_sections.clear()
        self.flush()
        self.assert_code("SAVE_REQUIRES_UPGRADE")
        self.assert_code("CONTRACT_REQUIRES_UPGRADE")

    def test_current_sections_can_reorder_but_brief_order_is_fixed(self) -> None:
        self.bind()
        self.save.update(save_id="save-02", save_rev="2", save_parent="save-01", commit_kind="checkpoint")
        self.save_sections = dict(reversed(list(self.save_sections.items())))
        self.contract_sections = dict(reversed(list(self.contract_sections.items())))
        self.flush()
        self.assert_valid()
        brief = self.read("MODULES/brine/SETTING_BRIEF.md")
        brief = brief.replace("## World identity", "## Swapped").replace("## What is ordinary", "## World identity").replace("## Swapped", "## What is ordinary")
        self.write("MODULES/brine/SETTING_BRIEF.md", brief)
        self.assert_code("SETTING_BRIEF_SECTION_ORDER")

    def test_active_safety_needs_real_entry_without_duplicate_flag(self) -> None:
        self.bind()
        self.save["safety_state"] = "active"
        self.flush()
        self.assert_code("SAFETY_ACTIVE_EMPTY")
        self.write("INSTANCE/SAFETY.md", "# SAFETY\n\nHard no:\n- No graphic injury descriptions.\n\nFade / veil:\n")
        self.assert_valid()
        self.save["safety_state"] = "floor-only"
        self.flush()
        self.assert_code("SAFETY_ENTRIES_INACTIVE")

    def test_unbound_and_bind_cannot_hide_prior_register_content(self) -> None:
        self.write("INSTANCE/KNOWN.md", self.read("INSTANCE/KNOWN.md").replace("\nnone\n", "\nAn earlier PC learned a secret.\n"))
        self.assert_code("INSTANCE_INITIAL_REGISTER")
        self.bind()
        self.assert_code("INSTANCE_INITIAL_REGISTER")

    def test_missing_metadata_cannot_hide_in_code_or_comments(self) -> None:
        self.bind()
        del self.save["evidence_through"]
        self.flush()
        self.write("INSTANCE/CURRENT_SAVE.md", self.read("INSTANCE/CURRENT_SAVE.md") + "\n```markdown\n| evidence_through | none |\n```\n<!-- | evidence_through | none | -->\n")
        self.assert_code("SAVE_MISSING_FIELD")

    def test_readable_section_tables_are_allowed(self) -> None:
        self.bind()
        table = "\n\n| Condition | Value |\n|---|---|\n| Outer fronds | intact |"
        self.save_sections["Character state"] += table
        self.flush()
        # A later checkpoint need not match the opening template.
        self.save.update(save_id="save-02", save_rev="2", save_parent="save-01", commit_kind="checkpoint")
        self.flush()
        self.assert_valid()

    def test_private_watch_pointer_resolves_without_disclosing_content(self) -> None:
        self.bind()
        self.save.update(save_id="save-02", save_rev="2", save_parent="save-01", commit_kind="checkpoint")
        self.save_sections["Active processes"] = "At the fourth tide inspect `INSTANCE/NOW.md#Watch alpha` before advancing water conditions."
        self.write("INSTANCE/NOW.md", "# NOW\n\n## Watch alpha\n\nPrivate established test state and its actual trigger are recorded here.\n")
        self.flush()
        self.assert_valid()
        self.write("INSTANCE/NOW.md", "# NOW\n\n## Different watch\n\nA different established private process.\n")
        self.assert_code("SAVE_RECORD_HEADING")

    def test_current_record_path_escape(self) -> None:
        self.bind()
        self.save_sections["Relevant records"] = "Read `../outside.md`."
        self.flush()
        self.assert_code("SAVE_RECORD_PATH")

    def test_module_capability_path_escape(self) -> None:
        self.bind()
        self.write("MODULES/brine/MODULE.md", "---\nid: brine\ntitle: Brine\nengine: freeform\n---\n# Brine\n\n## Capabilities\n\n| Capability | Entrypoint |\n|---|---|\n| TRUTH | ../../outside.md |\n")
        self.assert_code("MODULE_ENTRYPOINT_PATH")

    def test_archive_shard_path_escape(self) -> None:
        self.bind()
        self.archive_close()
        self.write("ARCHIVE/sessions/save-02/INDEX.md", self.read("ARCHIVE/sessions/save-02/INDEX.md").replace("File: episode.md", "File: ../../../outside.md"))
        self.assert_code("SESSION_SHARD_PATH")

    def test_pending_recovery_blocks_even_with_completed_text(self) -> None:
        self.bind()
        self.write("RECOVERY/ACTIVE.md", "operation_id: synthetic\nstatus: complete\n")
        self.assert_code("RECOVERY_PENDING")

    def test_active_handover_warns_bound_without_certifying_package(self) -> None:
        self.bind()
        self.write("HANDOVER/retained/RECEIPT.md", "status: imported\n")
        self.assert_valid()
        self.write("HANDOVER/ACTIVE.md", "status: complete\n")
        checker = self.assert_valid()
        finding = next(item for item in checker.findings if item.code == "HANDOVER_PAUSED")
        self.assertEqual("WARNING", finding.severity)
        self.assertIn("standalone TOOLS/handover.py checker", finding.message)
        self.assertIn("does not inspect the package", finding.message)

    def test_active_handover_rejected_in_unbound_kit(self) -> None:
        self.write("HANDOVER/ACTIVE.md", "")
        self.assert_code("HANDOVER_UNBOUND")

    def test_retained_completed_recovery_does_not_block(self) -> None:
        self.bind()
        self.write("RECOVERY/operation-01/RECORD.md", "# Recovery\n\nstatus: complete\n")
        self.assert_valid()

    def test_interrupted_save_directory_recovery_roundtrip(self) -> None:
        self.bind()
        self.archive_close()
        self.assert_valid()
        protected = ("INSTANCE/CURRENT_SAVE.md", "ARCHIVE/INDEX.md")
        before = {relative: (self.root / relative).read_bytes() for relative in protected}
        operation = "interrupted-save-03"
        session_directory = f"ARCHIVE/sessions/{operation}"
        nested_directory = session_directory + "/parts"
        new_files = (session_directory + "/INDEX.md", nested_directory + "/episode.md")
        directory_records = [("ARCHIVE/sessions", True, False), (session_directory, False, True), (nested_directory, False, True)]
        self.write(f"RECOVERY/{operation}/OPERATION.md", "# Recovery\n\nstatus: started\n\n" +
                   "\n".join(f"Directory: {path}; existed before: {old}; created by operation: {created}" for path, old, created in directory_records))
        self.write("RECOVERY/ACTIVE.md", f"operation_id: {operation}\nrecord: RECOVERY/{operation}/OPERATION.md\n")
        for relative, data in before.items():
            preimage = self.root / f"RECOVERY/{operation}/before/{relative}"
            preimage.parent.mkdir(parents=True, exist_ok=True)
            preimage.write_bytes(data)
            self.assertEqual(data, preimage.read_bytes())
        self.write(new_files[0], "# Incomplete session index\n")
        self.write(new_files[1], "# Failed staged evidence\n")
        self.write("INSTANCE/CURRENT_SAVE.md", "# Interrupted partial save\n")
        self.assert_code("RECOVERY_PENDING")

        for relative in protected:
            (self.root / relative).write_bytes((self.root / f"RECOVERY/{operation}/before/{relative}").read_bytes())
        for relative in new_files:
            target = (self.root / relative).resolve()
            target.relative_to(self.root.resolve())
            preserved = self.root / f"RECOVERY/{operation}/failed/{relative}"
            preserved.parent.mkdir(parents=True, exist_ok=True)
            preserved.write_bytes(target.read_bytes())
            target.unlink()
        self.assert_code("ARCHIVE_ORPHAN_SESSION")
        self.assertTrue((self.root / "RECOVERY/ACTIVE.md").exists())
        self.assertTrue((self.root / session_directory).is_dir())
        self.assertEqual([], list((self.root / nested_directory).iterdir()))
        self.assertTrue(all((self.root / relative).read_bytes() == data for relative, data in before.items()))

        removed = self.remove_recorded_empty_directories(directory_records)
        self.assertEqual([nested_directory, session_directory], removed)
        self.assertTrue((self.root / "ARCHIVE/sessions").is_dir())
        self.assertTrue((self.root / "ARCHIVE/sessions/save-02/episode.md").is_file())
        self.assertTrue((self.root / f"RECOVERY/{operation}/failed/{new_files[1]}").is_file())
        self.assertTrue(all((self.root / f"RECOVERY/{operation}/before/{relative}").read_bytes() == data for relative, data in before.items()))
        remaining = self.check().findings
        self.assertEqual({"RECOVERY_PENDING"}, {finding.code for finding in remaining if finding.severity in {"ERROR", "INCOMPLETE"}})
        self.write(f"RECOVERY/{operation}/OPERATION.md", "# Recovery\n\nstatus: restored\n\nProtected files and prior routes verified; listed empty new directories removed.\n")
        (self.root / "RECOVERY/ACTIVE.md").unlink()
        self.assert_valid()

    def test_recovery_preserves_preexisting_nonempty_and_uncreated_directories(self) -> None:
        records = [("scratch/preexisting", True, False), ("scratch/occupied", False, True), ("scratch/uncreated", False, False)]
        for relative, _old, _created in records:
            (self.root / relative).mkdir(parents=True)
        self.write("scratch/occupied/unexpected.md", "# Unrelated evidence\n\nPreserve this content.\n")
        (self.root / "scratch/unlisted").mkdir()
        self.assertEqual([], self.remove_recorded_empty_directories(records))
        self.assertTrue(all((self.root / relative).is_dir() for relative, _old, _created in records))
        self.assertTrue((self.root / "scratch/unlisted").is_dir())
        self.assertEqual("# Unrelated evidence\n\nPreserve this content.\n", self.read("scratch/occupied/unexpected.md"))

    def test_recovery_directory_cleanup_rejects_escapes_and_protected_material(self) -> None:
        self.write("RECOVERY/operation-01/OPERATION.md", "# Retained operation record\n")
        for relative in ("../outside", str(self.root), "RECOVERY/operation-01"):
            with self.subTest(path=relative), self.assertRaises(ValueError):
                self.remove_recorded_empty_directories([(relative, False, True)])
        self.assertTrue((self.root / "RECOVERY/operation-01/OPERATION.md").is_file())

    def test_optional_bearing_staleness_warns(self) -> None:
        self.bind()
        values = dict(campaign_id="brine-01", base_save_id="older-save", base_contract_id="agreement-01", status="provisional")
        self.write("INSTANCE/BEARING.md", record("Review notes", values, {"Provisional thoughts": "No preference inferred from one action."}))
        self.assert_valid()
        self.assert_code("BEARING_STALE_BASE", "WARNING")

    def test_changed_law_is_observed_not_rejected(self) -> None:
        self.write("OS/LAW.md", "# A revised GM core\n\nFollow the accepted agreement and portray the world.\n")
        checker = self.assert_valid()
        self.assertEqual(validate.sha256_bytes((self.root / "OS/LAW.md").read_bytes()), checker.metrics["law_sha256"])

    def test_missing_new_recovery_procedure(self) -> None:
        (self.root / "ADMIN/RECOVERY.md").unlink()
        self.assert_code("CORE_REQUIRED_FILE")

    def test_missing_or_empty_v08_lifecycle_documents(self) -> None:
        for relative in ("OS/AGENT_STATE.md", "ADMIN/UPGRADE_V08.md", "ADMIN/EVIDENCE_AUDIT.md", "ADMIN/SESSION.md"):
            original = self.read(relative)
            with self.subTest(path=relative, condition="missing"):
                (self.root / relative).unlink()
                findings = self.check().findings
                self.assertTrue(any(item.code == "CORE_REQUIRED_FILE" and item.path == relative for item in findings), findings)
            with self.subTest(path=relative, condition="empty"):
                self.write(relative, " \n")
                findings = self.check().findings
                self.assertTrue(any(item.code == "CORE_REQUIRED_EMPTY" and item.path == relative for item in findings), findings)
            self.write(relative, original)
        self.assert_valid()

    def test_existing_people_prose_needs_no_agent_state_fields(self) -> None:
        self.bind()
        self.save.update(save_id="save-02", save_rev="2", save_parent="save-01", commit_kind="checkpoint")
        self.save_sections["Relevant records"] += "\nCurrent contact: `INSTANCE/PEOPLE/tavi.md`."
        self.save_sections["Active processes"] = "At the fourth tide inspect `INSTANCE/NOW.md#Sluice watch`."
        owners = {
            "INSTANCE/PEOPLE/tavi.md": "# Tavi\n\nTavi respects Iri's work but dislikes its public criticism. Tavi promised access to the east sluice through the fourth tide. Tavi mistakenly believes the west channel is closed. Further personal interests have not been established.\n",
            "INSTANCE/NOW.md": "# NOW\n\n## Sluice watch\n\nThe east sluice access expires at the fourth tide. No inspection is scheduled before then.\n",
            "INSTANCE/KNOWN.md": "# KNOWN\n\nIri heard Tavi say that the west channel is closed; Iri has not verified it.\n",
        }
        for relative, content in owners.items():
            self.write(relative, content)
        self.flush()
        before = {relative: (self.root / relative).read_bytes() for relative in owners}
        self.assert_valid()
        self.assertEqual(before, {relative: (self.root / relative).read_bytes() for relative in owners})

    def test_unbound_cannot_contain_prior_pc(self) -> None:
        self.write("INSTANCE/CHAR/PC.md", "# Prior character\n\nAn earlier campaign character.\n")
        self.assert_code("INSTANCE_INITIAL_CONTENT")

    def test_bind_rejects_changed_character_copy(self) -> None:
        self.bind()
        self.write("INSTANCE/CHAR/PC.md", "# Iri\n\nUnaccepted additional powers.\n")
        self.assert_code("PC_BIND_COPY_MISMATCH")

    def test_bind_rejects_changed_opening_body(self) -> None:
        self.bind()
        self.write("MODULES/brine/T0_SAVE.md", self.read("MODULES/brine/T0_SAVE.md").replace("Opening scene.", "A different accepted opening."))
        self.assert_code("T0_BIND_SECTION")

    def test_bind_rejects_prior_person_record(self) -> None:
        self.bind()
        self.write("INSTANCE/PEOPLE/prior-person.md", "# Prior person\n\nA record carried from another run.\n")
        self.assert_code("INSTANCE_INITIAL_CONTENT")

    def test_upgraded_campaign_preserves_legacy_t0_source(self) -> None:
        self.bind()
        self.save.update(save_id="save-02", save_rev="2", save_parent="save-01", commit_kind="checkpoint")
        self.flush()
        legacy = record("T0_SAVE", dict(engine="freeform", module="brine", immediate_scene="Iri observes the rising water.", datetime="Third tide", place="Tidal observatory"), {})
        self.write("MODULES/brine/T0_SAVE.md", legacy)
        self.assert_valid()
        self.assert_code("T0_LEGACY_MAPPING", "WARNING")
        self.assertEqual(legacy, self.read("MODULES/brine/T0_SAVE.md"))
        self.write("MODULES/brine/T0_SAVE.md", legacy.replace("| engine | freeform |", "| engine | unknown-engine |"))
        self.assert_code("T0_BINDING_MISMATCH")

    def test_no_writes_and_honest_scope_in_json_report(self) -> None:
        self.bind()
        before, _ = validate.snapshot_tree(self.root)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = validate.main(["--root", str(self.root), "--json"])
        after, _ = validate.snapshot_tree(self.root)
        report = json.loads(output.getvalue())
        self.assertEqual(0, code, report["findings"])
        self.assertEqual(before, after)
        self.assertTrue(report["tree_stable_during_run"])
        self.assertTrue(report["target_validator_matches_executed"])
        self.assertEqual("NOT RUN", report["host_observation"]["result"])
        self.assertEqual("NOT CHECKED", report["semantic"]["result"])
        self.assertEqual("authoritative", report["snapshot_scope"])

    def test_scoped_snapshot_ignores_development_and_binary_content(self) -> None:
        self.bind()
        self.write(".work/large-copy/INSTANCE/NOW.md", "old fixture")
        self.write("MODULES/brine/map.png", "old binary")
        before, _ = validate.snapshot_tree(self.root, "authoritative")
        full_before, _ = validate.snapshot_tree(self.root, "workspace")
        self.write(".work/large-copy/INSTANCE/NOW.md", "new fixture")
        self.write("MODULES/brine/map.png", "new binary contents")
        after, _ = validate.snapshot_tree(self.root, "authoritative")
        full_after, _ = validate.snapshot_tree(self.root, "workspace")
        self.assertEqual(before, after)
        self.assertNotEqual(full_before, full_after)
        self.write("INSTANCE/NOW.md", "changed current fact")
        changed, _ = validate.snapshot_tree(self.root, "authoritative")
        self.assertNotEqual(after, changed)

    def test_explicit_workspace_snapshot_reports_no_exclusions(self) -> None:
        self.bind()
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = validate.main(["--root", str(self.root), "--json", "--snapshot-scope", "workspace"])
        report = json.loads(output.getvalue())
        self.assertEqual(0, code, report["findings"])
        self.assertEqual("workspace", report["snapshot_scope"])
        self.assertEqual([], report["snapshot_exclusions"])

    def test_target_validator_mismatch_has_valid_diagnostic_fields(self) -> None:
        self.bind()
        target = self.root / "TOOLS/validate.py"
        target.write_text(target.read_text(encoding="utf-8") + "\n# Different disposable target bytes.\n", encoding="utf-8")
        before, _ = validate.snapshot_tree(self.root)
        code, report = self.run_report()
        after, _ = validate.snapshot_tree(self.root)
        self.assertEqual(2, code)
        self.assertEqual("INCOMPLETE", report["structural"]["result"])
        self.assertFalse(report["target_validator_matches_executed"])
        self.assertTrue(report["tree_stable_during_run"])
        self.assertEqual(before, after)
        finding = next(item for item in report["findings"] if item["code"] == "VALIDATOR_TARGET_MISMATCH")
        self.assertEqual("the target validator was not byte-identical to the executed validator for the full run", finding["message"])
        self.assertEqual("TOOLS/validate.py", finding["path"])
        self.assertIsNone(finding["line"])

    def test_changed_executed_validator_has_valid_diagnostic_fields(self) -> None:
        self.bind()
        module_name = "disposable_validator_" + self.root.name.replace("-", "_")
        spec = importlib.util.spec_from_file_location(module_name, self.root / "TOOLS/validate.py")
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        self.addCleanup(sys.modules.pop, module_name, None)
        spec.loader.exec_module(module)
        original_run = module.Validator.run
        production_bytes = (HERE / "validate.py").read_bytes()

        def mutate_only_disposable_file(checker, initial_snapshot):
            original_run(checker, initial_snapshot)
            path = Path(module.__file__).resolve()
            path.relative_to(self.root.resolve())
            path.write_text(path.read_text(encoding="utf-8") + "\n# Disposable file changed during execution.\n", encoding="utf-8")

        module.Validator.run = mutate_only_disposable_file
        code, report = self.run_report(module)
        self.assertEqual(2, code)
        self.assertEqual("INCOMPLETE", report["structural"]["result"])
        self.assertFalse(report["tree_stable_during_run"])
        self.assertFalse(report["target_validator_matches_executed"])
        expected_messages = {
            "VALIDATOR_CHANGED_DURING_RUN": "the executed validator file changed while validation ran",
            "VALIDATOR_TARGET_MISMATCH": "the target validator was not byte-identical to the executed validator for the full run",
        }
        for diagnostic, message in expected_messages.items():
            finding = next(item for item in report["findings"] if item["code"] == diagnostic)
            self.assertEqual(message, finding["message"])
            self.assertEqual("TOOLS/validate.py", finding["path"])
            self.assertIsNone(finding["line"])
        self.assertTrue(all(item["line"] is None or type(item["line"]) is int for item in report["findings"]))
        self.assertEqual(production_bytes, (HERE / "validate.py").read_bytes())


if __name__ == "__main__":
    unittest.main(verbosity=2)
