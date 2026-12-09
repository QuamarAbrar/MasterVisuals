from __future__ import annotations

import base64
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "award-winning-visual-design" / "scripts"
sys.path.insert(0, str(SCRIPT))
import audit_case_studies

PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/pXcAAAAASUVORK5CYII="
)


class EvidenceAuditTests(unittest.TestCase):
    def make_case(self, root: Path) -> Path:
        (root / "screenshots").mkdir(parents=True)
        digest = hashlib.sha256(PNG).hexdigest()
        shots = []
        blocks = []
        map_lines = [
            "# Snapshot map", "",
            "| ID | File | Device / viewport | Region / capture method | Visible headings | Duplicate of | Observation | Finding IDs / reason |",
            "|---|---|---|---|---|---|---|---|",
        ]
        for n in range(1, 11):
            sid = f"S{n:02}"
            rel = f"screenshots/{sid}.png"
            (root / rel).write_bytes(PNG)
            shots.append({
                "id": sid,
                "responsive_pair_id": f"P{n if n <= 5 else n-5:02d}",
                "paired_with": f"S{n+5 if n <= 5 else n-5:02d}",
                "file": rel,
                "device": "desktop" if n <= 5 else "mobile",
                "viewport": {"width": 1440 if n <= 5 else 390, "height": 900 if n <= 5 else 844},
                "scroll_y": 0,
                "capture_method": "viewport_variant",
                "section_label": "fixture",
                "sha256": digest,
                "size_bytes": len(PNG),
                "duplicate_of": None if n == 1 else "S01",
            })
            blocks.append(
                f"### {sid} — `{rel}`\n\n"
                f"- **Viewport / device:** {'desktop' if n <= 5 else 'mobile'} viewport test\n"
                "- **Page region / state:** fixture only\n"
                "- **Capture position:** scrollY=0; fixture\n"
                "- **Visible headings:** fixture\n"
                "- **Visible controls:** none\n"
                f"- **Duplicate of:** {'none' if n == 1 else 'S01'}\n"
                "- **Composition / hierarchy:** Fixture field validates the detailed record parser only.\n"
                "- **Information architecture / navigation:** Fixture field validates the required heading.\n"
                "- **Typography / content rhythm:** Fixture field validates the required heading.\n"
                "- **Color / imagery / surfaces:** Fixture field validates the required heading.\n"
                "- **Controls / affordance:** No website behavior is asserted by this fixture.\n"
                "- **Accessibility signals:** No accessibility conclusion is asserted by this fixture.\n"
                "- **Observed:** Automated test fixture only; no design observation is asserted.\n"
                "- **UX significance:** This verifies that screenshot-level records are parsed independently.\n"
                "- **Implementation implication:** Never use an automated fixture as a real visual finding.\n"
                f"- **Responsive pair / comparison:** P{n if n <= 5 else n-5:02d} compare with S{n+5 if n <= 5 else n-5:02d}; fixture only.\n"
                "- **Finding IDs:** F01\n"
                "- **Confidence / verification:** low / automated fixture\n"
            )
            map_lines.append(
                f"| {sid} | `{rel}` | device fixture | fixture region | fixture heading | "
                f"{'—' if n == 1 else 'S01'} | Fixture observation cell is intentionally descriptive for the structural test. | F01 |"
            )
        metadata = {
            "schema_version": "1.2.0",
            "site_name": "Audit Fixture",
            "source_url": "https://example.test/",
            "captured_at_utc": "2026-12-10T00:00:00Z",
            "screenshots": shots,
        }
        (root / "capture_metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
        analysis = (
            "# Fixture\n\n> **Evidence status:** VERIFIED\n\n"
            "## Screenshot-by-screenshot map\n\n"
            + "\n".join(blocks)
            + "\n## Evidence-linked findings and skill mapping\n\n"
            + "### F01 — Audit parser fixture\n\n"
            + "- **Observed:** A controlled one-pixel test image was placed in each manifest path.\n"
            + "- **Interpretation:** This validates referential integrity only; it is not website UX evidence.\n"
            + "- **Implementation rule:** Require every snapshot to map to a finding or explicit reason.\n"
            + "- **Do not reuse when:** Never treat the synthetic fixture as a production design reference.\n"
            + "- **Evidence IDs:** " + ", ".join(f"S{n:02}" for n in range(1, 11)) + "\n"
            + "- **Skill destination:** references/wire-blueprints.md\n"
            + "- **Skill rule to add / amend / reject:** Keep screenshot IDs stable and require exact evidence links for every finding.\n"
            + "- **Confidence:** low\n- **Verification:** automated fixture parser test\n"
            + "\n## UX system synthesis\n\nFixture complete.\n"
        )
        (root / "ANALYSIS.md").write_text(analysis, encoding="utf-8")
        (root / "SNAPSHOT_MAP.md").write_text("\n".join(map_lines) + "\n", encoding="utf-8")
        return root

    def test_valid_case_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            case = self.make_case(Path(tmp))
            self.assertEqual(audit_case_studies.check_case(case), [])

    def test_untracked_image_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            case = self.make_case(Path(tmp))
            (case / "screenshots" / "orphan.png").write_bytes(PNG)
            self.assertTrue(any("Untracked image/video files" in x for x in audit_case_studies.check_case(case)))

    def test_image_tampering_fails_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            case = self.make_case(Path(tmp))
            (case / "screenshots" / "S01.png").write_bytes(PNG + b"tampered")
            self.assertTrue(any("sha256 mismatch" in x for x in audit_case_studies.check_case(case)))

    def test_unknown_finding_reference_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            case = self.make_case(Path(tmp))
            path = case / "ANALYSIS.md"
            path.write_text(path.read_text().replace("- **Finding IDs:** F01", "- **Finding IDs:** F99", 1))
            self.assertTrue(any("unknown finding IDs" in x for x in audit_case_studies.check_case(case)))

    def test_unmapped_snapshot_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            case = self.make_case(Path(tmp))
            path = case / "SNAPSHOT_MAP.md"
            path.write_text(path.read_text().replace("| F01 |", "| PENDING |", 1))
            self.assertTrue(any("SNAPSHOT_MAP" in x for x in audit_case_studies.check_case(case)))

    def test_manifest_filename_must_match_analysis_and_map(self):
        with tempfile.TemporaryDirectory() as tmp:
            case = self.make_case(Path(tmp))
            path = case / "SNAPSHOT_MAP.md"
            path.write_text(path.read_text().replace("`screenshots/S01.png`", "`screenshots/wrong.png`", 1))
            self.assertTrue(any("snapshot-map filename does not match manifest" in x for x in audit_case_studies.check_case(case)))

    def test_unsafe_manifest_path_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            case = self.make_case(Path(tmp))
            path = case / "capture_metadata.json"
            meta = json.loads(path.read_text())
            meta["screenshots"][0]["file"] = "../../outside.png"
            path.write_text(json.dumps(meta))
            self.assertTrue(any("unsafe file path" in x for x in audit_case_studies.check_case(case)))

    def test_finding_must_reference_real_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            case = self.make_case(Path(tmp))
            path = case / "ANALYSIS.md"
            text = path.read_text().replace("S01, S02, S03", "S99, S02, S03", 1)
            path.write_text(text)
            self.assertTrue(any("unknown evidence IDs" in x for x in audit_case_studies.check_case(case)))


if __name__ == "__main__":
    unittest.main()
