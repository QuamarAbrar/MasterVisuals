# MasterVisuals (v3.2.0)

> **Principal-level visual design, creative engineering, and anti-slop UI architecture for AI coding agents.**

MasterVisuals houses the [`award-winning-visual-design`](./award-winning-visual-design/SKILL.md) skill—combining **24 Awwwards SOTY & SOTD multi-screen case studies** with live multi-viewport reference captures, **8 rendered visual reference plates**, an **80-rule anti-card/anti-pill static linter** (`scripts/slop_audit.py`), and a **10-shot Playwright capture runner** (`scripts/capture_kit/capture_sites.py`).

---

## What's New in v3.2.0

- **24 Awwwards SOTY & SOTD Case Studies (`references/case-studies/`):** Architectural deconstructions spanning Yearly Benchmarks (*Lando Norris*, *Messenger*, *Igloo Inc*, *Opal Tadpole*, *Lusion v3*, *Scout Motors*, *Pangram Pangram*) and Nov–Dec 2026 SOTD winners (*Griflan Labs*, *Continuance*, *premotio*, *Monet 100*, *PDA Architecture*, *Garcy Studio*, *Kiss Branding*, *Casa Momo*, *Huxley Saga*, *Polpharma Biologics*, *Artemii Lebedev*, *SANTAL*, *Why Zero*, *Era Residence*, *Dropbox Brand*).
- **Live 10-Shot Multi-Viewport Capture Kit (`scripts/capture_kit/`):** Captures 5 desktop (`1440×960`) and 5 mobile (`390×844`) scroll-stop screenshots (`0% / 25% / 50% / 75% / 100%`) per reference site and syncs verified PNG sets directly into `references/case-studies/<study>/real-captures/`.
- **80-Rule Anti-Card / Anti-Pill Linter (`scripts/slop_audit.py`):** Enforces zero pill-badge spam on non-button tags, zero 3-column rounded card grids, zero `#000000`/`#FFFFFF`, zero `transition: all`, and zero banned AI fonts/copy.
- **Wire Blueprints & Reference Plates (`references/wire-blueprints.md`, `assets/plates/`):** Drop-in cardless hairline ledgers, `[ ]` corner-bracket telemetry cells, `100dvh` opening shots, and editorial arched frames.

---

## Repository Structure

```text
MasterVisuals/
├── LICENSE
├── README.md
└── award-winning-visual-design/
    ├── SKILL.md
    ├── assets/
    │   └── plates/                          # 8 rendered visual reference plates
    ├── references/
    │   ├── aesthetic-presets.md             # 6 OKLCH & typography presets
    │   ├── anti-slop-matrix.md              # 80 banned AI slop patterns
    │   ├── awwwards-catalog.md              # Full SOTY & SOTD catalog
    │   ├── awwwards-soty-and-sotd.md        # Yearly vs. daily synthesis matrix
    │   ├── component-and-motion-anatomy.md  # Atomic layout & GSAP formulas
    │   ├── master-prompts.md                # 4 production execution blueprints
    │   ├── wire-blueprints.md               # Cardless HTML/CSS wire architectures
    │   └── case-studies/                    # 24 SOTY/SOTD studies + real-captures/
    └── scripts/
        ├── slop_audit.py                    # 80-rule anti-card / anti-pill linter
        └── capture_kit/
            ├── capture_sites.py             # 10-shot multi-viewport capture runner
            ├── capture_sites_playwright.py  # Standalone Playwright runner
            ├── requirements.txt
            └── output/capture_report.txt    # Verified capture audit log
```

---

## Quick Installation

### Universal (`npx skills`)

```bash
npx skills add QuamarAbrar/MasterVisuals
```

### Manual Installation by Agent

```bash
git clone https://github.com/QuamarAbrar/MasterVisuals.git /tmp/MasterVisuals

# Claude Code
mkdir -p ~/.claude/skills && cp -r /tmp/MasterVisuals/award-winning-visual-design ~/.claude/skills/

# Gemini CLI
mkdir -p ~/.gemini/skills && cp -r /tmp/MasterVisuals/award-winning-visual-design ~/.gemini/skills/

# Codex CLI
mkdir -p ~/.agents/skills && cp -r /tmp/MasterVisuals/award-winning-visual-design ~/.agents/skills/
```

---

## 80-Rule Anti-Card / Anti-Pill Linter (`slop_audit.py`)

Run `slop_audit.py` before shipping any frontend code. It scans `.html`, `.css`, `.jsx`, `.tsx`, `.js`, `.ts`, `.vue`, and `.svelte` files (skipping `node_modules`) for banned AI fonts, raw `#000000`/`#FFFFFF`, pill badges on non-button elements, 3-column rounded card-grid spam, `transition: all`, thick `border-left` stripes, and LLM hype copy.

```bash
python3 award-winning-visual-design/scripts/slop_audit.py ./src
```

Exit codes: `0` = `PASS`, `1` = `[SLOP]` violations found, `2` = missing target argument.

---

## Live 10-Shot Playwright Capture Runner (`capture_kit`)

Refresh live multi-viewport reference captures across all 24 reference sites (`5` desktop `1440×960` + `5` mobile `390×844` scroll stops per site):

```bash
cd award-winning-visual-design/scripts/capture_kit
python3 -m pip install -r requirements.txt
python3 -m playwright install chromium
python3 capture_sites.py --sync-skill
```

Verified PNGs and `capture_metadata.json` are written to `references/case-studies/<study>/real-captures/`, with a full audit log in `scripts/capture_kit/output/capture_report.txt`. Blocked or unreachable domains are never fabricated.

---

## Obscura Headless Browser (`obscura mcp`) Configuration

```json
{
  "mcpServers": {
    "obscura-browser": {
      "command": "obscura",
      "args": ["mcp"]
    }
  }
}
```

---

## 6 Awwwards-Deconstructed Aesthetic Presets

| Preset | Domain & Lineage | Base & Accent (`OKLCH`) | Typography Pairing | Signature Mechanics |
| :--- | :--- | :--- | :--- | :--- |
| **Organic Tech** | Longevity clinics, botanical labs, editorial biotech | Warm Cream `oklch(95.2% 0.011 85)` + Fired Clay `oklch(56.8% 0.145 36)` | *Plus Jakarta Sans* + *Cormorant Garamond* Italic + *IBM Plex Mono* | `0.04` `<feTurbulence>` grain, `2rem–3rem` radii, sliding fill buttons |
| **Midnight Luxe** | Haute horlogerie, private wealth, architectural hospitality | Obsidian `oklch(14.5% 0.012 275)` + Brushed Champagne `oklch(74.5% 0.115 82)` | *Archivo* / *Neue Haas Grotesk* + *Playfair Display* Italic + *JetBrains Mono* | Horizontal hairlines, `power3.out` mask reveals, sticky protocol cards |
| **Brutalist Signal** | Quantitative trading desks, spatial telemetry, control rooms | Drafting Off-White `oklch(96.0% 0.006 85)` + Signal Red `oklch(57.5% 0.215 27)` | *Syne* / *Archivo Black* + *DM Serif Display* Italic + *Space Mono* | `50/50` split with `1px` divider, `[ ]` HUD brackets, `//` nav |
| **Architectural Atelier** | Architectural monographs, galleries, bespoke furniture | Warm Plaster `oklch(92.2% 0.011 78)` + Muted Terracotta `oklch(48.5% 0.132 34)` | *Instrument Serif* + *Manrope* | 5 vertical baseline grid lines, `25vw` watermark, arched masks |
| **Liquid Chrome** | Hardware industrial design, spatial OS, optical instruments | Anodized Silver `oklch(95.5% 0.004 250)` + Specular Conic Refraction | *Syne* (metallic gradient) + *Plus Jakarta Sans* | Spinning `conic-gradient` borders, cursor-repelling `<canvas>` pool |
| **Kinetic Telemetry** | Motorsport, Formula telemetry, real-time dev infrastructure | Carbon Pitch `oklch(12.5% 0.008 260)` + Volt Chartreuse `oklch(86.5% 0.195 115)` | *Archivo Black* / *Clash Display* + *JetBrains Mono* (`tabular-nums`) | Masked `skewY` reveals (`power4.out`), pinned horizontal sector scroll |

---

## License

MIT — see [`LICENSE`](./LICENSE).

<!-- BEGIN MASTER VISUALS EVIDENCE MAPPING README ADDENDUM -->

## Evidence-mapped UX research

MasterVisuals includes an evidence-led workflow for turning website screenshots into reusable design-engineering rules. Start with `award-winning-visual-design/references/site-specific-ux-mapping-guide.md`, then open the matching site guide. Each case study must contain one observation record per screenshot, five desktop/mobile comparison pairs, evidence-linked findings, and exact destinations/rules in the skill. Use `interaction-test-protocol.md` for behavioral and motion evidence; screenshots alone never prove these. Run `python3 award-winning-visual-design/scripts/audit_case_studies.py <case-study-folder> --skill-root award-winning-visual-design` before marking a study verified. Site-specific guides and registry lenses are prompts, not visual findings; never claim screenshot analysis until the image files have actually been inspected.

<!-- END MASTER VISUALS EVIDENCE MAPPING README ADDENDUM -->
