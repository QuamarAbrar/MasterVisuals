# MasterVisuals

> **Principal-level visual design, creative engineering, and anti-slop UI architecture for AI coding agents.**

MasterVisuals houses the [`award-winning-visual-design`](./award-winning-visual-design/SKILL.md) skill—a complete design system, motion choreography playbook, and deterministic static linter modeled on Awwwards Site of the Year and Site of the Month winners.

---

## Why MasterVisuals Eliminates AI Design Slop

Default LLM frontend output suffers from predictable failure modes: uncalibrated `#000000` / `#FFFFFF` contrast, generic `Inter` or `Space Grotesk` typography, 3-column icon-tile card grids, `transition: all` jank, and hollow marketing copy (*"Supercharge"*, *"Unleash"*, *"Seamless"*).

MasterVisuals replaces guesswork with enforceable engineering invariants:

- **Perceptual Color Physics (`OKLCH`):** Every palette is defined in `oklch(L% C H)` with hue-tinted neutrals (`C = 0.004–0.012`) and strict 60/30/10 restraint—banning raw `#000000` and `#FFFFFF`.
- **Typographic Tension:** High-contrast display pairings (serif italic drama or tight grotesque sans) with `tabular-nums` monospace telemetry, capped prose measure (`58ch–68ch`), and `text-wrap: balance`.
- **Anti-Slop Layout Discipline:** Replaces repetitive card grids and `border-left` accent stripes with `30–40%` breathing room, `1px` structural hairlines, asymmetric splits, and interactive micro-UIs.
- **Weighted Motion & State Completeness:** GPU-composited animations (`transform`, `opacity`, `clip-path`) with `gsap.context()` cleanup, `prefers-reduced-motion` support, and complete `default` / `hover` / `active` / `focus-visible` / `loading` / `empty` / `error` states.
- **Deterministic Verification:** Includes `slop_audit.py` for static anti-slop linting and integrates with Obscura headless browser (`obscura mcp`) for live visual QA.

---

## Repository Structure

```text
MasterVisuals/
├── LICENSE
├── README.md
└── award-winning-visual-design/
    ├── SKILL.md
    ├── references/
    │   ├── aesthetic-presets.md
    │   ├── anti-slop-matrix.md
    │   ├── component-and-motion-anatomy.md
    │   └── master-prompts.md
    └── scripts/
        └── slop_audit.py
```

---

## Quick Installation

### Universal (`npx skills`)

```bash
npx skills add QuamarAbrar/MasterVisuals
```

### Manual Installation by Agent

Clone the repository and copy (or symlink) `award-winning-visual-design/` into your agent's skills directory:

#### Claude Code (`~/.claude/skills/`)

```bash
git clone https://github.com/QuamarAbrar/MasterVisuals.git /tmp/MasterVisuals
mkdir -p ~/.claude/skills
cp -r /tmp/MasterVisuals/award-winning-visual-design ~/.claude/skills/award-winning-visual-design
```

#### Gemini CLI (`~/.gemini/skills/`)

```bash
git clone https://github.com/QuamarAbrar/MasterVisuals.git /tmp/MasterVisuals
mkdir -p ~/.gemini/skills
cp -r /tmp/MasterVisuals/award-winning-visual-design ~/.gemini/skills/award-winning-visual-design
```

#### Codex CLI (`~/.agents/skills/`)

```bash
git clone https://github.com/QuamarAbrar/MasterVisuals.git /tmp/MasterVisuals
mkdir -p ~/.agents/skills
cp -r /tmp/MasterVisuals/award-winning-visual-design ~/.agents/skills/award-winning-visual-design
```

---

## Obscura Headless Browser (`obscura mcp`) Configuration

The skill uses **Obscura MCP** (`obscura-browser`) for automated visual inspection at desktop (`1440x900`) and mobile (`390x844`) viewports—checking contrast ratios, horizontal overflow, touch targets, and visual hierarchy.

Add the following to your MCP client configuration (e.g. `~/.claude.json`, `~/.gemini/settings.json`, or your IDE's `mcpServers` config):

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

Select **one** preset per project based on domain fit (defined in [`references/aesthetic-presets.md`](./award-winning-visual-design/references/aesthetic-presets.md)):

| Preset | Domain & Lineage | Base & Accent (`OKLCH`) | Typography Pairing | Signature Mechanics |
| :--- | :--- | :--- | :--- | :--- |
| **Organic Tech** | Longevity clinics, botanical labs, editorial biotech | Warm Cream `oklch(95.2% 0.011 85)` + Deep Moss / Fired Clay `oklch(56.8% 0.145 36)` | *Plus Jakarta Sans* + *Cormorant Garamond* Italic + *IBM Plex Mono* | `0.04` `<feTurbulence>` grain, `2rem–3rem` radii, sliding fill buttons, diagnostic cards |
| **Midnight Luxe** | Haute horlogerie, private wealth, architectural hospitality | Obsidian `oklch(14.5% 0.012 275)` + Brushed Champagne `oklch(74.5% 0.115 82)` | *Archivo* / *Neue Haas Grotesk* + *Playfair Display* Italic + *JetBrains Mono* | Horizontal hairlines, `power3.out` mask reveals, champagne speculars, sticky protocol cards |
| **Brutalist Signal** | Quantitative trading desks, spatial telemetry, control rooms | Drafting Off-White `oklch(96.0% 0.006 85)` + Signal Red `oklch(57.5% 0.215 27)` | *Syne* / *Archivo Black* + *DM Serif Display* Italic + *Space Mono* | Strict `50/50` split with `1px` divider, `[ ]` HUD brackets, `//` nav, procedural `<canvas>` |
| **Architectural Atelier** | Architectural monographs, galleries, bespoke furniture | Warm Plaster `oklch(92.2% 0.011 78)` + Muted Terracotta `oklch(48.5% 0.132 34)` | *Instrument Serif* + *Manrope* | 5 vertical baseline grid lines, `25vw` watermark type, arched image masks, `gsap.quickTo` hover previews |
| **Liquid Chrome** | Hardware industrial design, spatial OS, optical instruments | Anodized Silver `oklch(95.5% 0.004 250)` + Specular Conic Refraction | *Syne* (metallic gradient) + *Plus Jakarta Sans* | Spinning `conic-gradient` liquid-metal borders, cursor-repelling `<canvas>` silver pool, 3D Soft-UI cards |
| **Kinetic Telemetry** | Motorsport, Formula telemetry, real-time dev infrastructure | Carbon Pitch `oklch(12.5% 0.008 260)` + Volt Chartreuse `oklch(86.5% 0.195 115)` | *Archivo Black* / *Clash Display* + *JetBrains Mono* (`tabular-nums`) | Masked `skewY` reveals (`power4.out`), pinned horizontal sector scroll, live telemetry tickers |

---

## Static Anti-Slop Linter (`slop_audit.py`)

Run `slop_audit.py` against any file or directory before shipping UI code. It scans `.html`, `.css`, `.jsx`, `.tsx`, `.js`, `.ts`, `.vue`, and `.svelte` files (skipping `node_modules`) for banned default fonts, raw `#000000`/`#FFFFFF`, AI hype buzzwords, contrarian triplets, `transition: all`, thick `border-left` stripes, and dummy placeholder copy.

```bash
# Audit a single file
python3 award-winning-visual-design/scripts/slop_audit.py path/to/index.html

# Audit an entire frontend directory
python3 award-winning-visual-design/scripts/slop_audit.py ./src
```

Exit codes:
- `0` — `PASS: Zero static anti-slop violations detected.`
- `1` — One or more `[SLOP]` violations found (prints `file:line -> reason`).
- `2` — Missing target argument.

---

## License

MIT — see [`LICENSE`](./LICENSE).
