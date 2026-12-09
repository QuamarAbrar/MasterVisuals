#!/usr/bin/env python3
"""Audit screenshot integrity and screenshot → finding → skill mapping.

This is a structural/evidence-reference gate, not an AI or human UX-quality judge.
It cannot decide whether an observation is insightful or whether an interaction claim
is true. Those require visual and interaction review.

Usage:
  python scripts/audit_case_studies.py path/to/site-study
  python scripts/audit_case_studies.py path/to/site-study --skill-root .
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any

ID_RE = re.compile(r"\b(?:S|I|M)\d{2,3}\b")
SCREENSHOT_ID_RE = re.compile(r"^S\d{2,3}$")
FINDING_HEADER = re.compile(r"(?m)^###\s+(F\d{2,3})\b.*$")
SCREENSHOT_HEADER = re.compile(r"(?m)^###\s+(S\d{2,3})\s+[—-]\s+`([^`]+)`\s*$")
PLACEHOLDER_RE = re.compile(r"\b(PENDING|TODO|TBD|PLACEHOLDER|FILL THIS IN)\b", re.I)


def field_value(block: str, field: str) -> str | None:
    match = re.search(rf"(?m)^-?\s*\*\*{re.escape(field)}:\*\*\s*(.*)$", block)
    return match.group(1).strip() if match else None


def split_markdown_row(line: str) -> list[str]:
    """Split a Markdown table row while respecting escaped pipe characters."""
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|"):
        text = text[:-1]
    cells: list[str] = []
    current: list[str] = []
    escaped = False
    for char in text:
        if escaped:
            current.append(char)
            escaped = False
        elif char == "\\":
            escaped = True
        elif char == "|":
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(char)
    if escaped:
        current.append("\\")
    cells.append("".join(current).strip())
    return cells


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative_path(value: Any) -> PurePosixPath | None:
    if not isinstance(value, str) or not value.strip():
        return None
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or "\\" in value:
        return None
    return path


def section_block(text: str, start: int, next_patterns: tuple[str, ...]) -> str:
    tail = text[start:]
    ends = []
    for pattern in next_patterns:
        match = re.search(pattern, tail[1:])
        if match:
            ends.append(match.start() + 1)
    return tail[: min(ends)] if ends else tail


def check_case(folder: Path, skill_root: Path | None = None) -> list[str]:
    issues: list[str] = []
    folder = folder.resolve()
    manifest_path = folder / "capture_metadata.json"
    analysis_path = folder / "ANALYSIS.md"
    map_path = folder / "SNAPSHOT_MAP.md"

    for path in (manifest_path, analysis_path, map_path):
        if not path.is_file():
            issues.append(f"Missing {path.name}")
    if issues:
        return issues

    try:
        meta = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"Cannot parse capture_metadata.json: {exc}"]

    analysis = analysis_path.read_text(encoding="utf-8")
    map_text = map_path.read_text(encoding="utf-8")
    shots = meta.get("screenshots")
    if not isinstance(shots, list) or len(shots) < 10:
        issues.append(
            f"Expected at least 10 screenshots in manifest; found "
            f"{len(shots) if isinstance(shots, list) else 'invalid'}"
        )
        shots = shots if isinstance(shots, list) else []

    ids = [shot.get("id") if isinstance(shot, dict) else None for shot in shots]
    if len(ids) != len(set(ids)):
        issues.append("Duplicate screenshot IDs in capture_metadata.json")
    for shot_id in ids:
        if not isinstance(shot_id, str) or not SCREENSHOT_ID_RE.fullmatch(shot_id):
            issues.append(f"Invalid screenshot ID: {shot_id!r}; expected S01, S02, ...")
    valid_screenshots = {value for value in ids if isinstance(value, str)}

    devices = [shot.get("device") for shot in shots if isinstance(shot, dict)]
    desktop_count, mobile_count = devices.count("desktop"), devices.count("mobile")
    if desktop_count < 5 or mobile_count < 5:
        issues.append(
            f"Expected >=5 desktop and >=5 mobile screenshots; found {desktop_count} / {mobile_count}"
        )
    if not meta.get("source_url") or not meta.get("captured_at_utc"):
        issues.append("Manifest lacks source_url or captured_at_utc")

    # Verify manifest references, image bytes, hashes, and duplicate annotations.
    hashes: dict[str, str] = {}
    listed_files: set[Path] = set()
    seen_ids: set[str] = set()
    shot_by_id = {shot.get("id"): shot for shot in shots if isinstance(shot, dict)}
    for shot in shots:
        if not isinstance(shot, dict):
            issues.append("A screenshot manifest entry is not an object")
            continue
        shot_id, relative = shot.get("id"), shot.get("file")
        rel_path = safe_relative_path(relative)
        if not shot_id or rel_path is None:
            issues.append(f"{shot_id or 'unknown screenshot'}: missing or unsafe file path")
            continue
        resolved = (folder / Path(*rel_path.parts)).resolve()
        if folder not in resolved.parents:
            issues.append(f"{shot_id}: screenshot path escapes study directory")
            continue
        listed_files.add(resolved)
        if resolved.suffix.lower() != ".png":
            issues.append(f"{shot_id}: expected PNG screenshot, got {resolved.suffix or 'no extension'}")
        if not resolved.is_file() or resolved.stat().st_size == 0:
            issues.append(f"{shot_id}: missing or empty screenshot {relative}")
            continue
        with resolved.open("rb") as stream:
            signature = stream.read(8)
        if signature != b"\x89PNG\r\n\x1a\n":
            issues.append(f"{shot_id}: invalid PNG signature: {relative}")
        digest = sha256_file(resolved)
        if shot.get("sha256") != digest:
            issues.append(f"{shot_id}: sha256 mismatch or missing hash")
        if shot.get("size_bytes") != resolved.stat().st_size:
            issues.append(f"{shot_id}: size_bytes mismatch or missing size")
        prior = hashes.get(digest)
        duplicate_of = shot.get("duplicate_of")
        if prior and duplicate_of != prior:
            issues.append(f"{shot_id}: duplicate pixels match {prior} but duplicate_of is not recorded as {prior}")
        if duplicate_of and (not prior or duplicate_of != prior):
            issues.append(f"{shot_id}: duplicate_of={duplicate_of!r} does not match an earlier identical capture")
        hashes.setdefault(digest, shot_id)
        if shot_id in seen_ids:
            issues.append(f"{shot_id}: duplicate manifest ID")
        seen_ids.add(shot_id)
        pair_id = shot.get("responsive_pair_id")
        partner_id = shot.get("paired_with")
        if not isinstance(pair_id, str) or not re.fullmatch(r"P\d{2}", pair_id):
            issues.append(f"{shot_id}: missing/invalid responsive_pair_id")
        if not isinstance(partner_id, str) or not SCREENSHOT_ID_RE.fullmatch(partner_id):
            issues.append(f"{shot_id}: missing/invalid paired_with screenshot ID")
        elif partner_id not in shot_by_id:
            issues.append(f"{shot_id}: paired_with references missing screenshot {partner_id}")
        else:
            partner = shot_by_id[partner_id]
            if partner.get("responsive_pair_id") != pair_id:
                issues.append(f"{shot_id}: responsive pair ID does not match {partner_id}")
            if partner.get("paired_with") != shot_id:
                issues.append(f"{shot_id}: responsive pair is not reciprocal with {partner_id}")
            if partner.get("device") == shot.get("device"):
                issues.append(f"{shot_id}: responsive pair {partner_id} is not a different device class")

    interaction_items = meta.get("interaction_evidence", [])
    if not isinstance(interaction_items, list):
        issues.append("interaction_evidence must be an array when present")
        interaction_items = []
    valid_interaction_ids: set[str] = set()
    for item in interaction_items:
        if not isinstance(item, dict):
            issues.append("An interaction_evidence entry is not an object")
            continue
        evidence_id = item.get("id")
        kind = item.get("kind")
        expected_prefix = "I" if kind == "interaction" else "M" if kind == "motion" else None
        if not expected_prefix or not isinstance(evidence_id, str) or not re.fullmatch(expected_prefix + r"\d{2,3}", evidence_id):
            issues.append(f"Interaction/motion evidence has invalid id/kind: {evidence_id!r} / {kind!r}")
            continue
        if evidence_id in valid_interaction_ids:
            issues.append(f"Duplicate interaction/motion evidence ID: {evidence_id}")
        valid_interaction_ids.add(evidence_id)
        relative = item.get("file")
        rel_path = safe_relative_path(relative)
        if rel_path is None:
            issues.append(f"{evidence_id}: missing or unsafe evidence file path")
            continue
        resolved = (folder / Path(*rel_path.parts)).resolve()
        if folder not in resolved.parents:
            issues.append(f"{evidence_id}: evidence path escapes study directory")
            continue
        listed_files.add(resolved)
        if not resolved.is_file() or resolved.stat().st_size == 0:
            issues.append(f"{evidence_id}: missing or empty evidence file {relative}")
            continue
        if resolved.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".mp4", ".webm"}:
            issues.append(f"{evidence_id}: unsupported evidence format {resolved.suffix}")
        if item.get("sha256") != sha256_file(resolved):
            issues.append(f"{evidence_id}: sha256 mismatch or missing hash")
        if item.get("size_bytes") != resolved.stat().st_size:
            issues.append(f"{evidence_id}: size_bytes mismatch or missing size")

    actual_media = {
        path.resolve() for path in folder.rglob("*")
        if path.is_file() and path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".mp4", ".webm"}
    }
    untracked = actual_media - listed_files
    if untracked:
        issues.append(
            "Untracked image/video files not represented in manifest: "
            + ", ".join(str(path.relative_to(folder)) for path in sorted(untracked))
        )

    # Parse screenshot and finding blocks once, then validate references bidirectionally.
    finding_matches = list(FINDING_HEADER.finditer(analysis))
    finding_ids = [match.group(1) for match in finding_matches]
    if len(finding_ids) != len(set(finding_ids)):
        issues.append("Duplicate Finding IDs in ANALYSIS.md")
    valid_findings = set(finding_ids)
    finding_evidence: dict[str, set[str]] = {}
    finding_destinations: dict[str, str] = {}

    for index, match in enumerate(finding_matches):
        end = finding_matches[index + 1].start() if index + 1 < len(finding_matches) else len(analysis)
        block = analysis[match.start():end]
        fid = match.group(1)
        for field in (
            "Observed", "Interpretation", "Implementation rule", "Do not reuse when",
            "Evidence IDs", "Skill destination", "Skill rule to add / amend / reject",
            "Confidence", "Verification",
        ):
            value = field_value(block, field)
            if not value or PLACEHOLDER_RE.search(value):
                issues.append(f"{fid}: missing or unresolved **{field}:**")
        evidence_value = field_value(block, "Evidence IDs") or ""
        evidence_ids = set(ID_RE.findall(evidence_value))
        if not evidence_ids:
            issues.append(f"{fid}: no screenshot/interaction IDs in Evidence IDs")
        unknown_evidence = evidence_ids - valid_screenshots - valid_interaction_ids
        if unknown_evidence:
            issues.append(f"{fid}: unknown evidence IDs {sorted(unknown_evidence)}")
        finding_evidence[fid] = evidence_ids

        destination = field_value(block, "Skill destination") or ""
        destination_path = safe_relative_path(destination)
        if destination_path is None or not destination_path.parts or destination_path.parts[0] != "references":
            issues.append(f"{fid}: Skill destination must be a safe relative references/ path")
        elif skill_root is not None:
            target = (skill_root / Path(*destination_path.parts)).resolve()
            if skill_root.resolve() not in target.parents or not target.is_file():
                issues.append(f"{fid}: Skill destination does not exist inside supplied skill root: {destination}")
        finding_destinations[fid] = destination
        rule = field_value(block, "Skill rule to add / amend / reject") or ""
        if PLACEHOLDER_RE.search(rule) or len(rule) < 18:
            issues.append(f"{fid}: Skill rule to add/amend/reject is missing or too vague")
        confidence = (field_value(block, "Confidence") or "").lower()
        if confidence not in {"low", "medium", "high"}:
            issues.append(f"{fid}: Confidence must be low, medium, or high")

    screenshot_matches = list(SCREENSHOT_HEADER.finditer(analysis))
    screenshot_record_ids = [match.group(1) for match in screenshot_matches]
    if len(screenshot_record_ids) != len(set(screenshot_record_ids)):
        issues.append("Duplicate screenshot records in ANALYSIS.md")
    for shot in shots:
        if not isinstance(shot, dict):
            continue
        sid, filename = shot.get("id"), shot.get("file")
        match = next((item for item in screenshot_matches if item.group(1) == sid), None)
        if match is None:
            issues.append(f"{sid}: no dedicated screenshot record in ANALYSIS.md")
            continue
        if match.group(2) != filename:
            issues.append(f"{sid}: analysis filename does not match manifest ({match.group(2)!r} vs {filename!r})")
        next_match = re.search(r"(?m)^###\s+(?:S\d{2,3}|F\d{2,3})\b|^##\s+", analysis[match.end():])
        end = match.end() + next_match.start() if next_match else len(analysis)
        block = analysis[match.start():end]
        for field in (
            "Composition / hierarchy", "Information architecture / navigation",
            "Typography / content rhythm", "Color / imagery / surfaces",
            "Controls / affordance", "Accessibility signals", "Observed",
            "UX significance", "Implementation implication",
            "Responsive pair / comparison", "Finding IDs", "Confidence / verification",
        ):
            value = field_value(block, field)
            if not value or PLACEHOLDER_RE.search(value):
                issues.append(f"{sid}: missing or unresolved **{field}:**")
            elif len(value) < (3 if field == "Finding IDs" else 8):
                issues.append(f"{sid}: **{field}:** is too short")
        pair_value = field_value(block, "Responsive pair / comparison") or ""
        if shot.get("responsive_pair_id") not in pair_value or shot.get("paired_with") not in pair_value:
            issues.append(f"{sid}: Responsive pair / comparison must name {shot.get('responsive_pair_id')} and {shot.get('paired_with')}")
        mapping = field_value(block, "Finding IDs") or ""
        if "NO_SEPARATE_FINDING:" in mapping:
            reason = mapping.split("NO_SEPARATE_FINDING:", 1)[1].strip()
            if len(reason) < 12:
                issues.append(f"{sid}: NO_SEPARATE_FINDING requires a meaningful reason")
        else:
            refs = set(re.findall(r"\bF\d{2,3}\b", mapping))
            if not refs:
                issues.append(f"{sid}: must map to Fxx or explain NO_SEPARATE_FINDING: reason")
            unknown = refs - valid_findings
            if unknown:
                issues.append(f"{sid}: references unknown finding IDs {sorted(unknown)}")
            for fid in refs & valid_findings:
                if sid not in finding_evidence.get(fid, set()):
                    issues.append(f"{sid}: {fid} does not cite this screenshot in its Evidence IDs field")

    if set(screenshot_record_ids) != valid_screenshots:
        missing_records = valid_screenshots - set(screenshot_record_ids)
        extra_records = set(screenshot_record_ids) - valid_screenshots
        if missing_records:
            issues.append(f"Screenshot records missing from ANALYSIS.md: {sorted(missing_records)}")
        if extra_records:
            issues.append(f"ANALYSIS.md has screenshot records absent from manifest: {sorted(extra_records)}")

    # Validate snapshot-map rows against the same manifest and analysis file.
    table_rows: dict[str, list[str]] = {}
    for line in map_text.splitlines():
        if not line.startswith("|"):
            continue
        cells = split_markdown_row(line)
        if len(cells) >= 8 and SCREENSHOT_ID_RE.fullmatch(cells[0]):
            if cells[0] in table_rows:
                issues.append(f"{cells[0]}: duplicate row in SNAPSHOT_MAP.md")
            table_rows[cells[0]] = cells
    for shot in shots:
        if not isinstance(shot, dict):
            continue
        sid = shot.get("id")
        cells = table_rows.get(sid)
        if not cells:
            issues.append(f"{sid}: missing row in SNAPSHOT_MAP.md")
            continue
        if len(cells) != 8:
            issues.append(f"{sid}: SNAPSHOT_MAP row must contain exactly 8 columns; found {len(cells)}")
            continue
        map_file = cells[1].strip("`")
        if map_file != shot.get("file"):
            issues.append(f"{sid}: snapshot-map filename does not match manifest")
        if PLACEHOLDER_RE.search(cells[6]) or len(cells[6]) < 20:
            issues.append(f"{sid}: SNAPSHOT_MAP observation is missing or too short")
        map_ref = cells[7]
        map_finding_ids = set(re.findall(r"\bF\d{2,3}\b", map_ref))
        if not (map_finding_ids or
                ("NO_SEPARATE_FINDING:" in map_ref and len(map_ref.split("NO_SEPARATE_FINDING:", 1)[1].strip()) >= 12)):
            issues.append(f"{sid}: SNAPSHOT_MAP must contain Fxx or a reasoned NO_SEPARATE_FINDING note")
        unknown_map_findings = map_finding_ids - valid_findings
        if unknown_map_findings:
            issues.append(f"{sid}: SNAPSHOT_MAP references unknown Finding IDs {sorted(unknown_map_findings)}")
        analysis_block_match = next((item for item in screenshot_matches if item.group(1) == sid), None)
        if analysis_block_match:
            next_block = re.search(r"(?m)^###\s+(?:S\d{2,3}|F\d{2,3})\b|^##\s+", analysis[analysis_block_match.end():])
            end_block = analysis_block_match.end() + next_block.start() if next_block else len(analysis)
            analysis_block = analysis[analysis_block_match.start():end_block]
            analysis_mapping = field_value(analysis_block, "Finding IDs") or ""
            analysis_refs = set(re.findall(r"\bF\d{2,3}\b", analysis_mapping))
            if map_finding_ids != analysis_refs:
                issues.append(f"{sid}: SNAPSHOT_MAP finding IDs do not match ANALYSIS.md")
            if ("NO_SEPARATE_FINDING:" in map_ref) != ("NO_SEPARATE_FINDING:" in analysis_mapping):
                issues.append(f"{sid}: SNAPSHOT_MAP no-finding reason does not match ANALYSIS.md")
        if PLACEHOLDER_RE.search(map_ref):
            issues.append(f"{sid}: SNAPSHOT_MAP mapping still contains a placeholder")

    extra_map_ids = set(table_rows) - valid_screenshots
    if extra_map_ids:
        issues.append(f"SNAPSHOT_MAP has rows absent from manifest: {sorted(extra_map_ids)}")

    status = re.search(r"(?m)^> \*\*Evidence status:\*\*\s*(PENDING|PARTIAL|VERIFIED)\s*$", analysis)
    if not status:
        issues.append("Missing Evidence status declaration in ANALYSIS.md")
    elif status.group(1) != "VERIFIED":
        issues.append(f"Study status is {status.group(1)}; VERIFIED is required after all evidence/QA is complete")
    if PLACEHOLDER_RE.search(analysis):
        issues.append("ANALYSIS.md contains unresolved PENDING/TODO/TBD/PLACEHOLDER text")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case_study_folder", type=Path)
    parser.add_argument("--skill-root", type=Path,
                        help="Optional path to award-winning-visual-design; validates each mapped reference exists")
    args = parser.parse_args()
    if not args.case_study_folder.is_dir():
        parser.error(f"Not a directory: {args.case_study_folder}")
    if args.skill_root is not None and not (args.skill_root / "SKILL.md").is_file():
        parser.error(f"--skill-root must contain SKILL.md: {args.skill_root}")

    issues = check_case(args.case_study_folder, args.skill_root.resolve() if args.skill_root else None)
    if issues:
        print(f"FAIL: {len(issues)} evidence-mapping issue(s) in {args.case_study_folder}")
        for issue in issues:
            print("[EVIDENCE]", issue)
        return 1
    print(f"PASS: screenshot assets, records, finding references, map rows, and skill destinations are structurally consistent — {args.case_study_folder}")
    print("Human visual, interaction, motion, accessibility, and design judgement review remains mandatory.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
