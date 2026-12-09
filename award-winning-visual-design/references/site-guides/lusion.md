# 05 — Lusion | Site-specific UX evidence guide

> **Status:** PENDING — inspection prompts only; no screenshot-specific findings are asserted.  
> **Canonical target:** https://lusion.co/  
> **Category:** creative studio / immersive

## Why this site is in the research set

Use this study to investigate the experience-design problems typical of **creative studio / immersive**. Do not assume the site implements any of the patterns below until the screenshots or interactions prove it.

## Site-specific inspection questions

1. How does the opening sequence balance spectacle with clear studio positioning?
2. How are project selection, case-study depth, and back navigation structured?
3. How does the experience adapt to narrow viewports and reduced motion?

## Targeted investigation checklist

- Separate studio positioning, project discovery, project detail, and case-study navigation into distinct tasks.
- Capture transitions and loading states independently; record motion fallback and mobile constraints.
- Check whether project thumbnails convey useful information before interaction.

## Ten-snapshot paired inspection map

The capture registry assigns five desktop/mobile pairs. The region label and actual visible content in `capture_metadata.json` override these intended roles if they differ.

| Pair | Desktop | Mobile | Intended region | This site's UX questions |
|---|---|---|---|---|
| P01 | `S01` | `S06` | Opening / hero | Separate studio positioning, project discovery, project detail, and case-study navigation into distinct tasks. |
| P02 | `S02` | `S07` | Upper content | Capture transitions and loading states independently; record motion fallback and mobile constraints. |
| P03 | `S03` | `S08` | Main content | How does the opening sequence balance spectacle with clear studio positioning? |
| P04 | `S04` | `S09` | Lower content / conversion | How are project selection, case-study depth, and back navigation structured? |
| P05 | `S05` | `S10` | Footer / end state | Check whether project thumbnails convey useful information before interaction. |

## Promotion into MasterVisuals

Use the screenshot IDs above as evidence anchors, not as proof by themselves. For every finding, keep **Observed → Interpretation → Implementation rule** separate, cite exact IDs, specify constraints and failure modes, and map the rule to an exact skill file.

### Candidate destinations (not findings)

- `references/component-and-motion-anatomy.md`
- `references/aesthetic-presets.md`
- `references/wire-blueprints.md`

### Questions before accepting a reusable rule

- Is the pattern directly visible or interaction-tested in the cited evidence?
- Does it solve a transferable user problem, rather than copy this brand's surface styling?
- Does it preserve keyboard/touch parity, reduced-motion behavior, responsiveness, and readable content?
- Does it conflict with an existing MasterVisuals rule or the v3.1 non-negotiables?
- Is the implementation mechanism actually inspected, or is it clearly marked as a hypothesis?

## Snapshot-level completion status

Do not change this guide to VERIFIED until all ten actual screenshot files are inspected, every snapshot maps to a valid finding or reasoned `NO_SEPARATE_FINDING`, the findings map to exact skill rules, and the structural audit passes.
