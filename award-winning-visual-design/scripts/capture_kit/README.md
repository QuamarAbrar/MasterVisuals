# Live Reference Website Snapshot Capture Kit

Integrated into `award-winning-visual-design/scripts/capture_kit/` to capture **10 genuine browser viewport screenshots** (5 desktop at `1440x960` across `0% / 25% / 50% / 75% / 100%` scroll stops + 5 mobile at `390x844` across `0% / 25% / 50% / 75% / 100%` scroll stops) for 24 reference websites.

## Setup & Execution (macOS)

```bash
cd ~/.claude/skills/award-winning-visual-design/scripts/capture_kit
python3 -m pip install -r requirements.txt
python3 -m playwright install chromium

# Capture all 24 sites into output/<slug>.zip + output/all_sites_bundle.zip
python3 capture_sites.py

# Capture AND sync real PNG sets directly into references/case-studies/<study>/real-captures/
python3 capture_sites.py --sync-skill
```

## Outputs
- `output/<site-slug>.zip`: 10 genuine PNG screenshots + `capture_metadata.json` + `README.txt` (written only when all 10 captures succeed).
- `output/all_sites_bundle.zip`: Master bundle of all completed per-site archives.
- `output/capture_report.txt`: Exact success/failure audit log (never fabricates screenshots for unreachable or bot-blocked URLs).
