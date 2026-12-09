# Case-Study Evidence Index

This index distinguishes the two source sets to avoid mixing old inspiration targets with the handover's Awwwards study roster.

## Capture-kit target set

`website-registry.json` contains 24 actual URLs from the supplied capture-kit ZIP. Every entry has an inspection lens and `PENDING` evidence status. Capture script output should be stored as:

```text
references/case-studies/<site-slug>/
  screenshots/S01-*.png ... S10-*.png
  capture_metadata.json
  SNAPSHOT_MAP.md
  ANALYSIS.md
```

The standard IDs are `S01`–`S05` desktop and `S06`–`S10` mobile. Responsive comparison pairs are `S01↔S06` through `S05↔S10`, with pair IDs `P01`–`P05`. The manifest is the source of truth for actual filenames, section labels, viewport metadata, and duplicate hashes. See `site-specific-ux-mapping-guide.md` for the 24 tailored inspection plans.

## Handover v3.1 study set

`handover-study-roster.json` records the 24 numbered studies described by the handover. Its source archive was not available in this session. Do not synthesize screenshots or use the capture-kit site URLs as substitutions. When the archive becomes available, preserve its original screenshot names and add a manifest mapping original filename to stable evidence ID.

## Per-site UX guides

Open `site-guides/<site-slug>.md` for each target. These guides contain site-specific research questions and a snapshot-pair focus, not pre-verified findings. Actual screenshots must be inspected before making claims.

## Required completion criteria

For each study, maintain:

1. source provenance and canonical URL;
2. exact screenshot inventory and file hashes;
3. one written inspection record per screenshot;
4. evidence-linked findings with exact screenshot/interaction IDs;
5. a specific skill destination and exact reusable rule for every finding;
6. responsive comparison and explicit unverified behavior;
7. successful structural audit and human visual review.
