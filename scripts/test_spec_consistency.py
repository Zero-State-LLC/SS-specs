#!/usr/bin/env python3
"""Targeted prose regressions; not a simulation or release-acceptance test.

Run from any directory: python3 -B scripts/test_spec_consistency.py
"""
from pathlib import Path
from copy import deepcopy
import hashlib
import json
import re
import unittest
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "specs/001-single-level-vertical-slice"


class SpecConsistencyTests(unittest.TestCase):
    def test_receipt_archive_status_and_decision_references(self):
        migration = (SPEC / "receipt-contract-migration.md").read_text()
        decisions = (SPEC / "decisions.md").read_text()
        tasks = (SPEC / "tasks.md").read_text()
        self.assertIn("Decision: D-123.", migration)
        self.assertIn("## D-123 — versioned diagnostic receipt", decisions)
        self.assertIn("T1061 Adopt the D-123 receipt repair", tasks)
        for status in (".currentUnverified", ".historicalUnverified", ".unrecognized"):
            self.assertIn(status, migration)
            self.assertIn(status, decisions)
        self.assertIn("Reading alone does not certify schema conformance", migration)

    def test_receipt_v2_contract_regressions(self):
        # Synthetic shape coverage, not a claim of runtime serialization evidence.
        schema = json.loads((ROOT / "contracts/run-receipt-002.schema.json").read_text())
        validator = Draft202012Validator(schema)
        receipt = {
            "schemaVersion": "run-receipt-002",
            "identity": {"rulesetVersion": "ss-rules-015", "contentVersion": "civic-seam-content-010",
                         "arenaVersion": "civic-seam-arena-005", "replaySchemaVersion": "runtime-kernel-001"},
            "seed": 1, "outcome": "failure", "elapsedTicks": 1, "finalDigest": "a" * 64,
            "player": {"finalIntegrity": 0, "damageTaken": 100, "integrityRestored": 0},
            "exposure": {"final": 0, "peak": 0, "finalState": "hidden", "lockdownEntered": False},
            "combat": {"damageDealt": 0, "defeatsByArchetype": {}},
            "objectives": {
                "combatAuthority": {"mobEncountersComplete": 0, "mobEncountersRequired": 3, "currentNode": "M-A",
                                    "elite": {"id": "improper-search-daemon", "defeated": False},
                                    "boss": {"id": "algorithmic-moderate", "defeated": False, "phasesReached": []},
                                    "complete": False},
                "networkBlackout": {"camerasDestroyed": 0, "camerasTotal": 8, "complete": False},
                "extractionArmed": False},
            "cameraPlacement": {"version": "camera-placement-001", "placementSeed": 1, "selectedSockets": [
                {"socketId": "socket-01", "cameraEntityId": 18446744073709551615, "housingFamily": "municipalDome"}]},
            "cameraDestructions": [{"cameraId": "18446744073709551615", "tick": 1,
                                    "housingFamily": "municipalDome", "wasDetectingPlayer": False,
                                    "source": "civicPulse", "exposureBefore": 0, "exposureAfter": 0,
                                    "triggeredLockdown": False}],
            "camerasDamaged": 1, "camerasDestroyed": 1, "tamperExposureApplied": 0,
            "cameraObjective": {"destroyed": 1, "total": 8, "complete": False},
            "upgrade": None, "boss": {"phasesReached": [], "defeated": False}, "diagnostics": [],
            "presentation": {"tutorialsEnabled": True, "hudScale": 1000, "handedness": "right",
                             "reducedMotion": False, "reducedFlash": False, "reducedSensory": False}}
        for outcome in ("success", "failure", "invalid"):
            for upgrade in (None, *({"id": item, "contractVersion": "upgrades-003"}
                                   for item in ("signalJammer", "ricochetPulse", "ghostStep"))):
                candidate = deepcopy(receipt)
                candidate.update(outcome=outcome, upgrade=upgrade)
                validator.validate(candidate)

        def objects(value, path=()):
            if isinstance(value, dict):
                yield path, value
                for key, child in value.items():
                    yield from objects(child, path + (key,))
            elif isinstance(value, list):
                for index, child in enumerate(value):
                    yield from objects(child, path + (index,))

        def at(value, path):
            for key in path:
                value = value[key]
            return value

        # Every fixed object's required keys and additional-property boundary.
        for path, value in objects(receipt):
            if path == ("combat", "defeatsByArchetype"):
                continue
            for key in value:
                candidate = deepcopy(receipt)
                del at(candidate, path)[key]
                self.assertFalse(validator.is_valid(candidate), (path, key))
            candidate = deepcopy(receipt)
            at(candidate, path)["unexpected"] = True
            self.assertFalse(validator.is_valid(candidate), path)

        for path, value in [(("schemaVersion",), "run-receipt-001"),
                            (("identity", "rulesetVersion"), "ss-rules-999"),
                            (("seed",), 18446744073709551616),
                            (("finalDigest",), "a" * 64 + "\n"),
                            (("cameraDestructions", 0, "cameraId"), "1\n"),
                            (("objectives", "extractionArmed"), "false"),
                            (("exposure", "finalState"), "unknown"),
                            (("upgrade",), "signalJammer"),
                            (("upgrade",), {"id": "unknown", "contractVersion": "upgrades-003"}),
                            (("upgrade",), {"id": "ghostStep"}),
                            (("upgrade",), {"id": "ghostStep", "contractVersion": "upgrades-003", "extra": 1})]:
            candidate = deepcopy(receipt)
            at(candidate, path[:-1])[path[-1]] = value
            self.assertFalse(validator.is_valid(candidate), path)
        versions = json.loads((ROOT / "contracts/versions.json").read_text())
        self.assertEqual(versions["componentContracts"]["runReceipt"], "run-receipt-002")
        self.assertEqual(hashlib.sha256((ROOT / "contracts/run-receipt-001.schema.json").read_bytes()).hexdigest(),
                         "b163b06de53e56bdc93610ac463eacc9c3af8eca97c51c38187d430b405bb325")

    def test_lockdown_epochs_and_release_timing(self):
        spec = (SPEC / "spec.md").read_text()
        exposure = (SPEC / "exposure.md").read_text()
        order = (SPEC / "simulation-order.md").read_text()
        fr = next(line for line in spec.splitlines() if "**FR-016:**" in line)
        self.assertIn("once per latch epoch", fr)
        self.assertNotIn("exactly once per run", fr)
        self.assertNotIn("nothing but recovery ever lowers", exposure)
        self.assertIn("Before the Court release", exposure)
        self.assertIn("once per latch epoch", order)
        vector = next(line for line in exposure.splitlines() if "| EX-021 |" in line)
        self.assertIn("700/`lockdown`", vector)
        self.assertNotIn("ends at 1000", vector)
        self.assertIn("floor above 700 does not raise it", exposure)

    def test_result_surfaces_remain_separate(self):
        spec = (SPEC / "spec.md").read_text()
        shell = (SPEC / "run-shell.md").read_text()
        acceptance = (SPEC / "acceptance.md").read_text()
        fr = next(line for line in spec.splitlines() if "**FR-045:**" in line)
        for boundary in ("receipt", "terminal card", "Share", "rehearsal"):
            self.assertIn(boundary, fr)
        self.assertIn("no seed, no receipt, no identifier", shell)
        for check in ("receipt", "terminal card", "Share", "RS-036", "RS-041"):
            self.assertIn(check, next(line for line in acceptance.splitlines() if "A-012 " in line))
        self.assertNotIn("is undecided", shell.split("### 7.2", 1)[1].split("### 7.3", 1)[0])

    def test_result_authorities_preserve_medals_and_serialization_limits(self):
        spec = (SPEC / "spec.md").read_text()
        acceptance = (SPEC / "acceptance.md").read_text()
        receipts = (SPEC / "events-receipts-replays.md").read_text()
        fr = next(line for line in spec.splitlines() if "**FR-045:**" in line)
        card = fr.split("terminal card", 1)[1].split("Share MUST", 1)[0]
        self.assertIn("medal", card)
        gate = next(line for line in acceptance.splitlines() if "A-012 " in line)
        self.assertIn("medal", gate)
        for text in (fr, gate):
            self.assertIn("when state can be serialized", text)
        surface = receipts.split("## Result screen", 1)[1].split("## Acceptance vectors", 1)[0]
        self.assertNotIn("Required visible fields:", surface)
        self.assertIn("FR-045", surface)
        self.assertIn("D-081", surface)
        self.assertIn("D-095", surface)
        self.assertIn("evidence-only", surface)

    def test_environment_inventory_matches_manifest(self):
        manifest = json.loads((ROOT / "contracts/presentation-assets-004.json").read_text())
        ids = manifest["environmentAssetIds"]
        prose = (SPEC / "visual-assets.md").read_text()
        declared = re.search(r"The array names (\d+) IDs:", prose)
        assert declared is not None, "missing environment count"
        self.assertEqual(int(declared[1]), len(ids))
        table = prose.split("The array names", 1)[1].split("The solid IDs", 1)[0]
        covered = []
        for label, prefix in (("Ground tiles", "env_ground_"), ("Solids", "env_solid_"),
                              ("Camera housings", "env_camera_"), ("Street props", "env_prop_"),
                              ("Motif sheets", "env_motif_"), ("Fog layers", "env_fog_")):
            subset = [asset for asset in ids if asset.startswith(prefix)]
            row = re.search(r"\| " + label + r" \| (\d+) \|", table)
            assert row is not None, label
            self.assertEqual(int(row[1]), len(subset), label)
            covered.extend(subset)
        self.assertEqual(set(covered), set(ids))
        self.assertEqual(len(covered), len(set(covered)))

    def test_stage1_25d_contracts_and_canonical_shell(self):
        versions = json.loads((ROOT / "contracts/versions.json").read_text())
        cc = versions["componentContracts"]
        self.assertEqual(versions["rulesetVersion"], "ss-rules-015")
        self.assertEqual(versions["contentVersion"], "civic-seam-content-010")
        self.assertEqual(versions["arenaVersion"], "civic-seam-arena-005")
        self.assertEqual(cc["visualLanguage"], "visual-language-002")
        self.assertEqual(cc["clipMetadata"], "clip-metadata-002")
        self.assertEqual(cc["presentationAssets"], "presentation-assets-004")
        self.assertEqual(cc["arenaPresentation"], "arena-presentation-001")
        self.assertEqual(cc["runShell"], "run-shell-001")

        vl2 = json.loads((ROOT / "contracts/visual-language-002.json").read_text())
        self.assertEqual(vl2["filtering"], "linearWithMipmaps")
        self.assertEqual(len(vl2["atlases"]), 8)
        self.assertTrue(all(a.endswith(".spriteatlas") for a in vl2["atlases"]))
        self.assertFalse(vl2["readability"]["runtimeOutlineReadback"])

        cm2 = json.loads((ROOT / "contracts/clip-metadata-002.json").read_text())
        by_id = {c["clipId"]: c for c in cm2["clips"]}
        self.assertEqual(len(by_id["player_move"]["frameIds"]), 64)
        self.assertEqual(len(by_id["player_settle"]["frameIds"]), 16)
        self.assertTrue(by_id["autonomousInformant_anticipate"]["loop"])
        self.assertIn("algorithmicModerate_idle", by_id)
        self.assertIn("algorithmicModerate_move", by_id)

        shell = (SPEC / "run-shell.md").read_text()
        self.assertIn("Status: CANONICAL", shell)
        for label in ("`PAUSED`", "`RESUME`", "`RESTART`", "`SETTINGS`", "`TITLE`"):
            self.assertIn(label, shell)

        hud = (SPEC / "hud-tutorial.md").read_text()
        self.assertIn("3 HITS • DESTRUCTION ADDS EXPOSURE", hud)

    def test_whole_scene_benchmark_authority_and_traceability(self):
        # Documentation consistency only, never a visual acceptance test.
        intent = ROOT / "intent/2026-11-16-whole-scene-benchmark-clarification.md"
        self.assertIn("**Status:** accepted", intent.read_text())
        self.assertIn("05:49:09 UTC", intent.read_text())
        benchmark = (SPEC / "benchmark-production.md").read_text()
        self.assertEqual(benchmark.count("### Whole-scene review contract"), 1)
        for name in ("spec.md", "visual-reference.md", "acceptance.md",
                     "decisions.md", "plan.md", "tasks.md", "visual-production.md",
                     "civic-seam-visual-direction.md"):
            with self.subTest(document=name):
                text = (SPEC / name).read_text()
                self.assertIn("benchmark-production.md#whole-scene-review-contract", text)
        for name in ("spec.md", "visual-reference.md", "acceptance.md", "decisions.md"):
            with self.subTest(authority=name):
                text = (SPEC / name).read_text()
                self.assertIn("street-corner-approved-concept.png", text)
                self.assertIn("whole-scene visual benchmark", text)
        reference = (SPEC / "visual-reference.md").read_text()
        self.assertIn("projection-study history, not a substitute visual benchmark", reference)
        self.assertNotIn("must agree on the midpoint reference", reference)
        self.assertNotIn("before choosing the production projection", benchmark)
        self.assertNotIn("midpoint study guides final elevation",
                         (SPEC / "civic-seam-visual-direction.md").read_text())
        self.assertNotIn("midpoint study informs the production angle",
                         (SPEC / "visual-production.md").read_text())
        decision = (SPEC / "decisions.md").read_text().split(
            "## D-104 clarification: whole-scene benchmark (2026-11-16)", 1)[1].split("\n## ", 1)[0]
        self.assertIn(intent.name, decision)
        self.assertIn("05:49:09 UTC", decision)

    def test_whole_scene_review_matrix_and_acceptance_boundaries(self):
        benchmark = (SPEC / "benchmark-production.md").read_text()
        contract = benchmark.split("### Whole-scene review contract", 1)[1].split("\n## ", 1)[0]
        acceptance = (SPEC / "acceptance.md").read_text().split(
            "### Whole-scene acceptance clarification, 2026-11-16", 1)[1].split("\n### ", 1)[0]
        dimensions = ("Composition", "Viewpoint and scale", "Materials and palette",
                      "Lighting", "Grounding", "HUD/field readability")
        rows = re.findall(r"^\| ([^|]+) \|", contract, re.M)
        self.assertEqual(rows, ["Review dimension", *dimensions])
        for dimension in dimensions:
            self.assertIn(f"**{dimension.lower()}**", acceptance.lower())
        for text in (contract, acceptance):
            for boundary in ("HUD/field-on", "native size", "50% scale", "grayscale",
                             "technical verification", "coordinator visual review",
                             "owner acceptance", "production admission", "UNREGISTERED",
                             "release5/13", "0.375s", "D-105"):
                with self.subTest(boundary=boundary):
                    self.assertIn(boundary, text)
        self.assertIn("dense legal encounter", contract)
        self.assertIn("dense legal-encounter", acceptance)
        self.assertIn("A coordinator pass does not imply owner acceptance", contract)
        self.assertIn("No new numerical visual tolerance is adopted", contract)
        self.assertIn("secondary diagnostics", contract)
        self.assertIn("preserve the control", contract)
        self.assertIn("cannot pass the whole-scene gate", contract)

    def test_whole_scene_sequence_preserves_production_gates(self):
        benchmark = (SPEC / "benchmark-production.md").read_text()
        fidelity = benchmark.split("## BP-012", 1)[1].split("\n## ", 1)[0]
        self.assertIn("necessary but not sufficient for production admission", fidelity)
        self.assertIn("precede detailed expansion of rejected samples", fidelity)
        plan_text = (SPEC / "plan.md").read_text()
        d134_plan = plan_text.split(
            "## D-134 execution order: 2026-11-30", 1)[1].split("\n## ", 1)[0]
        self.assertIn("readability-reconciliation.md", d134_plan)
        self.assertIn("existing visual/device/merge gates", d134_plan)
        plan = plan_text.split(
            "## Historical execution order: 2026-11-16", 1)[1].split("\n### ", 1)[0]
        self.assertIn("Shared integration is reviewed throughout", plan)
        self.assertIn("D-105", plan)
        self.assertNotIn("then environment, followed by shared integration", plan)
        tasks = (SPEC / "tasks.md").read_text()
        for task in range(1042, 1047):
            self.assertRegex(tasks, rf"(?m)^- \[ \] T{task}\b")
        for task in range(1062, 1067):
            self.assertRegex(tasks, rf"(?m)^- \[x\] T{task}\b")
        decisions = (SPEC / "decisions.md").read_text()
        self.assertIn("### D-138:", decisions)
        self.assertIn("ACCEPTED (D-138)", decisions)

    def test_task_summary_matches_canonical_checkboxes(self):
        tasks = (SPEC / "tasks.md").read_text()
        rows = re.findall(r"^- \[([ x])\] (T\d+[A-Z]?)\b", tasks, re.M)
        self.assertEqual(len(rows), len({task for _, task in rows}))
        open_ids = {task for state, task in rows if state == " "}
        summary = tasks.split("## Open task reconciliation", 1)[1].split("A harness is", 1)[0]
        declared = re.search(r"The (\d+) unchecked tasks", summary)
        assert declared is not None, "missing open-task count"
        self.assertEqual(int(declared[1]), len(open_ids))
        grouped = re.findall(r"\bT\d+[A-Z]?\b", summary.split("They group", 1)[1])
        self.assertEqual(set(grouped), open_ids)
        self.assertEqual(len(grouped), len(open_ids))
        kanban = (ROOT / "docs/kanban.md").read_text()
        self.assertIn("T807 remains checked", kanban)
        self.assertIn("SS-runtime #32", kanban)
        self.assertNotIn("does not close T903, T904, T802, or T807", kanban)


if __name__ == "__main__":
    unittest.main(verbosity=2)
