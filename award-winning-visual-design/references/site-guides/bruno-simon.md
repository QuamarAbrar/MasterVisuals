# 04 — Bruno Simon | Site-specific UX evidence guide

> **Status:** PENDING — inspection prompts only; no screenshot-specific findings are asserted.  
> **Canonical target:** https://bruno-simon.com/  
> **Category:** interactive portfolio / 3D

## Why this site is in the research set

Use this study to investigate the experience-design problems typical of **interactive portfolio / 3D**. Do not assume the site implements any of the patterns below until the screenshots or interactions prove it.

## Site-specific inspection questions

1. How are controls, goals, and navigation discoverable in an unusual 3D environment?
2. What information is available without completing the interactive experience?
3. How can keyboard, touch, reduced-motion, and low-performance users access the portfolio content?

## Targeted investigation checklist

- Map every visible control to a user goal: move, inspect, navigate, open a project, or recover from an accidental interaction.
- Check if the portfolio content remains reachable without mastering the 3D environment; record an alternate path if present.
- Use interaction/video evidence for camera movement, physics, hover, key bindings, and collision behavior; screenshots only show rendered states.

## Ten-snapshot paired inspection map

The capture registry assigns five desktop/mobile pairs. The region label and actual visible content in `capture_metadata.json` override these intended roles if they differ.

| Pair | Desktop | Mobile | Intended region | This site's UX questions |
|---|---|---|---|---|
| P01 | `S01` | `S06` | Opening / hero | Map every visible control to a user goal: move, inspect, navigate, open a project, or recover from an accidental interaction. |
| P02 | `S02` | `S07` | Upper content | Check if the portfolio content remains reachable without mastering the 3D environment; record an alternate path if present. |
| P03 | `S03` | `S08` | Main content | How are controls, goals, and navigation discoverable in an unusual 3D environment? |
| P04 | `S04` | `S09` | Lower content / conversion | What information is available without completing the interactive experience? |
| P05 | `S05` | `S10` | Footer / end state | Use interaction/video evidence for camera movement, physics, hover, key bindings, and collision behavior; screenshots only show rendered states. |

## Promotion into MasterVisuals

Use the screenshot IDs above as evidence anchors, not as proof by themselves. For every finding, keep **Observed → Interpretation → Implementation rule** separate, cite exact IDs, specify constraints and failure modes, and map the rule to an exact skill file.

### Candidate destinations (not findings)

- `references/component-and-motion-anatomy.md`
- `references/wire-blueprints.md`
- `references/anti-slop-matrix.md`

### Questions before accepting a reusable rule

- Is the pattern directly visible or interaction-tested in the cited evidence?
- Does it solve a transferable user problem, rather than copy this brand's surface styling?
- Does it preserve keyboard/touch parity, reduced-motion behavior, responsiveness, and readable content?
- Does it conflict with an existing MasterVisuals rule or the v3.1 non-negotiables?
- Is the implementation mechanism actually inspected, or is it clearly marked as a hypothesis?

## Snapshot-level completion status

Do not change this guide to VERIFIED until all ten actual screenshot files are inspected, every snapshot maps to a valid finding or reasoned `NO_SEPARATE_FINDING`, the findings map to exact skill rules, and the structural audit passes.
