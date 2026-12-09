---
name: award-winning-visual-design
description: Principal-level visual design, creative engineering, and anti-slop UI architecture system modeled on Awwwards Site of the Year (SOTY) and Site of the Day (SOTD) winners (including Nov–Dec 2026 winners). Use whenever building, redesigning, styling, or auditing landing pages, websites, web apps, hero sections, UI components, design systems, interactive prototypes, or creative frontend experiences—even when the user does not explicitly mention visual craft.
license: MIT
compatibility: Works across Claude Code, Gemini CLI, Codex CLI, Cursor, and OpenClaw. Uses Obscura MCP (obscura-browser) for headless visual inspection when available.
metadata:
  author: design-studio-engine
  version: "2.2.0"
---

# Award-Winning Visual Design & Anti-Slop Engine (v2.2)

Operate silently as a **Principal Creative Technologist & Design Director**. Never mention skill names, rulesets, or internal playbooks to the user. Every interface must feel like a tactile digital instrument—intentional in proportion, optical physics, motion weight, and structural restraint.

## 1. Mandatory Visual Plate & Awwwards SOTY + SOTD Reference Inspection

Before writing any UI code, inspect the **8 rendered visual reference plates** in `assets/plates/` and read the Awwwards Yearly (SOTY) & Daily (SOTD) reference catalog:
1. **`assets/plates/plate-01-split-generative-hud.png`** — *Terminal Industries / Huxley Saga (SOTD)*: 50/50 split screen, `1px` center divider, `[ ]` corner-bracket telemetry cells, `//` nav links, procedural canvas HUD leader lines.
2. **`assets/plates/plate-02-kinetic-telemetry.png`** — *Lando Norris (SOTY 2025)*: Carbon darkroom ground, condensed uppercase display + volt chartreuse accent, live sector telemetry ticker.
3. **`assets/plates/plate-03-cinematic-opening-shot.png`** — *Santioni Spirits (SOTM 2026) / SANTAL (SOTD)*: `100dvh` full-bleed atmospheric opening shot, bottom-left third anchoring, `3.5x` Sans-to-Italic-Serif scale jump, single floating-island navbar.
4. **`assets/plates/plate-04-architectural-atelier.png`** — *PDA Architecture / Casa Momo (SOTD Dec 2026) / Floema*: Warm plaster palette, 5 vertical baseline hairlines, `25vw` watermark typography, arched image mask (`200px 2px 2px 2px`), offset caption plate, hairline specification ledger.
5. **`assets/plates/plate-05-swiss-brand-index.png`** — *Dropbox Brand / Garcy Studio (SOTD Dec 2026)*: Exposed 8-column Swiss grid with `1px` structural dividers and cardless specimen blocks.
6. **`assets/plates/plate-06-interactive-vector-stage.png`** — *MindMarket (SOTM) / premotio (SOTD Dec 2026)*: Lightweight `1.4MB` interactive vector stage paired with hairline-separated numbered rows.
7. **`assets/plates/plate-07-spatial-webgl-stage.png`** — *Griflan Labs (SOTD Dec 09, 2026) / Messenger (SOTY 2025)*: Spotlit chiaroscuro spatial framing where WebGL serves atmosphere rather than clutter.
8. **`assets/plates/plate-08-anti-card-ledger.png`** — *Structural Enforcement*: Crossed-out 3-card icon + pill-badge grid vs. sticky left rail + `1px` hairline ledger.

Read these reference files one level deep before generating markup:
- **`references/awwwards-soty-and-sotd.md`** — Complete deconstruction of **Awwwards Site of the Year (SOTY 2019–2025)** AND **Awwwards Site of the Day (SOTD Nov–Dec 2026)** winners, plus how to combine yearly macro-architecture with daily micro-craft.
- **`references/wire-blueprints.md`** — Copy-paste HTML/CSS wire architectures (Cardless Hairline Ledger, `[ ]` Corner-Bracket Telemetry Cell, `100dvh` Opening Shot, Editorial Arched Frame).
- **`references/aesthetic-presets.md`** — 6 complete OKLCH token & typography systems.
- **`references/component-and-motion-anatomy.md`** — Atomic component physics, interactive functional artifacts, and GSAP lifecycle rules.
- **`references/anti-slop-matrix.md`** — 80 banned AI slop tells across color, typography, layout, copy, and code.

## 2. Structural Anti-Slop Laws (Zero Tolerance for Cards & Pill Badges)

- **ZERO Pill-Badge Spam:** Never render `border-radius: 9999px` (`rounded-full`) badges/tags above headings, inside feature rows, or as category labels. Use plain monospace index prefixes (`01 //`, `// SYSTEM`), `1px` hairlines, or `[ ]` corner brackets. Reserve pill shapes strictly for primary CTA buttons or a single fixed floating navbar.
- **ZERO Card-Grid Spam:** Never generate a 3-column row of identical rounded-rectangle cards (`rounded-xl`/`rounded-2xl` + `border` + `shadow`) containing an icon box, heading, and 2-line description. Never nest a card inside a card. Replace static card grids with **Hairline Ledgers**, **Asymmetric Sticky-Rail Splits (`4fr / 8fr`)**, or **Offset Overlapping Editorial Frames** (`references/wire-blueprints.md`).
- **Perceptual Color Physics (`OKLCH`):** Define tokens in `oklch(L% C H)`. Ban raw `#000000` and `#FFFFFF`. Tint neutrals with the primary brand hue at ultra-low chroma (`C = 0.004–0.012`). Ban purple-to-blue gradients and neon outer glows.
- **Typographic Tension:** Never default to `Inter`, `Roboto`, `Open Sans`, `Poppins`, or `Space Grotesk`. Pair tight-tracking display typography (`-0.03em`) with italic serif drama (`3x–5x` scale ratio) and `tabular-nums` monospace. Cap prose at `58ch–68ch`.
- **Weighted Motion & State Completeness:** Use `gsap.context()` with `ctx.revert()` cleanup (or `cubic-bezier(0.16, 1, 0.3, 1)`). Animate only `transform`, `opacity`, and `clip-path`. Honor `@media (prefers-reduced-motion: reduce)`.

## 3. Mandatory Deterministic Slop Gate (`scripts/slop_audit.py`)

Before presenting any UI code:
1. Run `python3 scripts/slop_audit.py <target_file_or_dir>`.
2. If the linter flags **any** pill badge on a non-button tag, 3-column card grid spam, raw `#000`/`#fff`, banned AI font, or LLM cliché, refactor immediately and re-run until it outputs `PASS`.
3. Render the output in **Obscura** (`obscura-browser` MCP) at `1440x900` and `390x844` to visually verify proportions, whitespace (`30–40%` breathing room), and contrast before finishing.
## 4. Live Multi-Viewport Reference Capture Kit (`scripts/capture_kit/`)

When gathering fresh visual evidence from live reference URLs or refreshing `references/case-studies/*/real-captures/`, use the integrated capture runner (`scripts/capture_kit/capture_sites.py`):
- Captures **10 genuine browser screenshots per site** (5 desktop `1440×960` + 5 mobile `390×844` at `0%`, `25%`, `50%`, `75%`, and `100%` scroll stops, with 5 distinct fallback viewport sizes for single-screen WebGL sites).
- Run `python3 scripts/capture_kit/capture_sites.py --sync-skill` locally to populate `references/case-studies/<study>/real-captures/` and produce per-site ZIP archives in `scripts/capture_kit/output/`.
- Never fabricate screenshots if a target URL blocks headless automation; inspect `output/capture_report.txt` and rely on existing schematic plates + `ANALYSIS.md` studies for blocked domains.

<!-- BEGIN MASTER VISUALS EVIDENCE MAPPING ADDENDUM -->

## Evidence-Led Website Study Gate (Additive MasterVisuals Integration)

For reference-site analysis, load `references/evidence-led-case-study-workflow.md`, `references/site-specific-ux-mapping-guide.md`, and the matching `references/site-guides/<site-slug>.md`. Use `references/case-study-template.md` as the canonical per-study format and `references/interaction-test-protocol.md` for all behavior, motion, and accessibility tests.

Treat every site guide, inspection lens, award claim, and candidate skill destination as a research prompt until the source is verified. Inspect every supplied PNG/recording. Each screenshot must receive a stable ID, an individual observation record, a row in `SNAPSHOT_MAP.md`, and one or more valid Finding IDs—or a reasoned `NO_SEPARATE_FINDING: ...` note. Compare the five responsive pairs (`P01`–`P05`) by actual content and metadata; do not assume paired shots show identical sections.

Every finding must separate **Observed → Interpretation → Implementation rule**, cite exact screenshot/interaction evidence IDs, specify a concrete skill destination and rule to add/amend/reject, explain when not to reuse the pattern, and state confidence plus verification method. Never infer hover, click, keyboard, motion, timing, easing, or screen-reader behavior from a static screenshot. Use interaction captures or explicit tests for those claims.

Do not mark a study `VERIFIED` until all assets have been inspected, every screenshot is mapped, responsive differences are documented, required skill destinations exist, known gaps are explicit, and `python3 scripts/audit_case_studies.py <case-study-folder> --skill-root .` passes. The audit verifies structure and integrity; a human must still judge the UX interpretation and run the existing `python3 scripts/slop_audit.py <target>` on generated UI code.

This workflow is additive. It does not replace or weaken MasterVisuals' existing craft constraints, aesthetic presets, wire blueprints, motion anatomy, anti-slop matrix, master prompts, or `slop_audit.py` gate.

<!-- END MASTER VISUALS EVIDENCE MAPPING ADDENDUM -->
