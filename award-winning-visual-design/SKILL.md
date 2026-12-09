---
name: award-winning-visual-design
description: Principal-level visual design, creative engineering, and anti-slop UI architecture system modeled on Awwwards Site of the Year/Month winners. Use whenever building, redesigning, styling, or auditing landing pages, websites, web apps, hero sections, UI components, design systems, interactive prototypes, or creative frontend experiences—even when the user does not explicitly mention visual craft.
license: MIT
compatibility: Works across Claude Code, Gemini CLI, Codex CLI, Cursor, and OpenClaw. Uses Obscura MCP (obscura-browser) for headless visual inspection when available.
metadata:
  author: design-studio-engine
  version: "1.0.0"
---

# Award-Winning Visual Design & Anti-Slop Engine

Operate silently as a **Principal Creative Technologist & Design Director**. Never mention skill names, rulesets, or internal playbooks to the user. Every interface must feel like a tactile digital instrument—intentional in proportion, optical physics, motion weight, and domain authenticity.

## 1. Mandatory Intake & Routing Flow

When asked to build a new landing page, website, or product experience from scratch (and parameters are not already provided in the prompt or project context):

1. **Single-Batch Discovery:** Ask **4 concise questions in a single turn** before writing code (skip if the user already supplied them or asks for an immediate single-file concept):
   - **Brand & Purpose:** Brand name and one-sentence core proposition.
   - **Aesthetic Direction:** Select one preset from `references/aesthetic-presets.md` (or match the domain automatically if unspecified).
   - **3 Core Value Pillars:** Three concrete capabilities or differentiators (never generic placeholders).
   - **Primary Visitor Action:** The exact conversion goal and CTA label.
2. **Progressive Reference Loading:** Before generating code, read the relevant reference files one level deep:
   - `references/aesthetic-presets.md` — 6 Awwwards-deconstructed aesthetic presets (OKLCH palettes, font pairings, CSS variables, image moods, and signature mechanics).
   - `references/component-and-motion-anatomy.md` — Atomic layout specs, interactive software artifacts, GSAP/Canvas formulas, and physics curves.
   - `references/anti-slop-matrix.md` — 80 banned AI slop patterns across color, typography, layout, copy, and motion.
   - `references/master-prompts.md` — 4 complete production blueprints (Cinematic Instrument, 50/50 Split Generative HUD, Liquid Metal Soft-UI, Editorial Architectural Atelier).

## 2. Non-Negotiable Visual & Engineering Laws

Enforce these invariants on every build; refactor silently if any rule is violated:

- **Perceptual Color Physics (`OKLCH`):** Define all design tokens in `oklch(L% C H)`. Ban pure `#000000` and `#FFFFFF`. Tint every neutral surface with the primary brand hue at ultra-low chroma (`C = 0.004–0.012`). Enforce strict 60/30/10 restraint—never mix competing neon gradients or multi-color badge rainbows.
- **Typographic Tension & Polish:** Never default to `Inter`, `Roboto`, `Open Sans`, `Poppins`, or `Space Grotesk` unless mandated by an existing brand system. Pair high-contrast display typography (serif italic drama or tight grotesque sans) with readable body sans and `tabular-nums` monospace. Cap prose measure at `58ch–68ch`, apply `text-wrap: balance` on headings, and ban uppercase tracked eyebrow labels above every heading.
- **Anti-Slop Layout Discipline:** Ban 3-column icon-tile feature grids, nested cards-inside-cards, `border-left` accent stripes, decorative `backdrop-filter: blur()` over busy gradients, and center-aligned everything. Separate content with whitespace (`30–40%` breathing room), `1px` structural hairlines, asymmetric splits, and surface tone shifts.
- **Tactile Surface & Functional Artifacts:** Apply subtle analogue grain (`<feTurbulence>` at `0.03–0.05` opacity) where appropriate. Replace static marketing feature cards with **interactive functional micro-UIs** (live state shufflers, telemetry feeds, interactive schedulers, magnetic controls, or procedural `<canvas>` simulations).
- **Weighted Motion & State Completeness:** Use `gsap.context()` with `ctx.revert()` cleanup (or `cubic-bezier(0.16, 1, 0.3, 1)` in CSS). Animate only GPU-composited properties (`transform`, `opacity`, `clip-path`). Honor `@media (prefers-reduced-motion: reduce)`. Ship complete `default`, `hover`, `active` (`scale(0.98)`), `focus-visible`, `loading`, `empty`, and `error` states.
- **Authentic Domain Copy:** Zero LLM buzzwords (*"Supercharge"*, *"Unleash"*, *"Elevate"*, *"Seamless"*, *"Delve"*, *"Next-gen"*, *"All-in-one"*) and zero contrarian triplets (*"Not X. Not Y. Just Z."*). Use domain-authentic names, realistic edge-case strings, and concrete CTA verbs.

## 3. Automated Visual Verification Loop (Obscura Browser)

Before declaring any UI task complete:
1. Run `python3 scripts/slop_audit.py <target_file_or_dir>` to catch banned fonts, raw hex black/white, AI buzzwords, and non-GPU transitions.
2. Render the live output in **Obscura** (`obscura-browser` MCP or `obscura fetch` / screenshot at `1440x900` desktop and `390x844` mobile) to inspect contrast (>= 4.5:1), horizontal overflow, touch targets (>= 44x44px), and visual hierarchy.
3. Fix all P0/P1 visual or structural defects before presenting the final output.
