# 15 — Framer | Site-specific UX evidence guide

> **Status:** PENDING — inspection prompts only; no screenshot-specific findings are asserted.  
> **Canonical target:** https://www.framer.com/  
> **Category:** SaaS / website builder

## Why this site is in the research set

Use this study to investigate the experience-design problems typical of **SaaS / website builder**. Do not assume the site implements any of the patterns below until the screenshots or interactions prove it.

## Site-specific inspection questions

1. How are creator, business, and agency audiences routed?
2. How are templates, examples, and interactive demos used to reduce uncertainty?
3. How does the path from inspiration to editing or publishing work?

## Targeted investigation checklist

- Trace the journey from inspiration/template discovery to editing, publishing, and site ownership.
- Compare routes and terminology for individual creators, agencies, and businesses.
- Inspect whether previews communicate the editable result, constraints, and required next step.

## Ten-snapshot paired inspection map

The capture registry assigns five desktop/mobile pairs. The region label and actual visible content in `capture_metadata.json` override these intended roles if they differ.

| Pair | Desktop | Mobile | Intended region | This site's UX questions |
|---|---|---|---|---|
| P01 | `S01` | `S06` | Opening / hero | Trace the journey from inspiration/template discovery to editing, publishing, and site ownership. |
| P02 | `S02` | `S07` | Upper content | Compare routes and terminology for individual creators, agencies, and businesses. |
| P03 | `S03` | `S08` | Main content | How are creator, business, and agency audiences routed? |
| P04 | `S04` | `S09` | Lower content / conversion | How are templates, examples, and interactive demos used to reduce uncertainty? |
| P05 | `S05` | `S10` | Footer / end state | Inspect whether previews communicate the editable result, constraints, and required next step. |

## Promotion into MasterVisuals

Use the screenshot IDs above as evidence anchors, not as proof by themselves. For every finding, keep **Observed → Interpretation → Implementation rule** separate, cite exact IDs, specify constraints and failure modes, and map the rule to an exact skill file.

### Candidate destinations (not findings)

- `references/wire-blueprints.md`
- `references/component-and-motion-anatomy.md`
- `references/master-prompts.md`

### Questions before accepting a reusable rule

- Is the pattern directly visible or interaction-tested in the cited evidence?
- Does it solve a transferable user problem, rather than copy this brand's surface styling?
- Does it preserve keyboard/touch parity, reduced-motion behavior, responsiveness, and readable content?
- Does it conflict with an existing MasterVisuals rule or the v3.1 non-negotiables?
- Is the implementation mechanism actually inspected, or is it clearly marked as a hypothesis?

## Snapshot-level completion status

Do not change this guide to VERIFIED until all ten actual screenshot files are inspected, every snapshot maps to a valid finding or reasoned `NO_SEPARATE_FINDING`, the findings map to exact skill rules, and the structural audit passes.
