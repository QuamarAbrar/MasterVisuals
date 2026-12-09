# 08 — Active Theory | Site-specific UX evidence guide

> **Status:** PENDING — inspection prompts only; no screenshot-specific findings are asserted.  
> **Canonical target:** https://activetheory.net/  
> **Category:** creative technology / agency

## Why this site is in the research set

Use this study to investigate the experience-design problems typical of **creative technology / agency**. Do not assume the site implements any of the patterns below until the screenshots or interactions prove it.

## Site-specific inspection questions

1. How is technical capability communicated through the experience itself?
2. How do project stories expose role, contribution, and outcomes?
3. What are the loading, fallback, and motion-control behaviors?

## Targeted investigation checklist

- Determine how the experience demonstrates capability while keeping the studio offer and project information findable.
- For case studies, inspect problem, role, process, outcome, and credits as a complete information sequence.
- Capture loading and fallback behavior separately from static presentation.

## Ten-snapshot paired inspection map

The capture registry assigns five desktop/mobile pairs. The region label and actual visible content in `capture_metadata.json` override these intended roles if they differ.

| Pair | Desktop | Mobile | Intended region | This site's UX questions |
|---|---|---|---|---|
| P01 | `S01` | `S06` | Opening / hero | Determine how the experience demonstrates capability while keeping the studio offer and project information findable. |
| P02 | `S02` | `S07` | Upper content | For case studies, inspect problem, role, process, outcome, and credits as a complete information sequence. |
| P03 | `S03` | `S08` | Main content | How is technical capability communicated through the experience itself? |
| P04 | `S04` | `S09` | Lower content / conversion | How do project stories expose role, contribution, and outcomes? |
| P05 | `S05` | `S10` | Footer / end state | Capture loading and fallback behavior separately from static presentation. |

## Promotion into MasterVisuals

Use the screenshot IDs above as evidence anchors, not as proof by themselves. For every finding, keep **Observed → Interpretation → Implementation rule** separate, cite exact IDs, specify constraints and failure modes, and map the rule to an exact skill file.

### Candidate destinations (not findings)

- `references/component-and-motion-anatomy.md`
- `references/wire-blueprints.md`
- `references/master-prompts.md`

### Questions before accepting a reusable rule

- Is the pattern directly visible or interaction-tested in the cited evidence?
- Does it solve a transferable user problem, rather than copy this brand's surface styling?
- Does it preserve keyboard/touch parity, reduced-motion behavior, responsiveness, and readable content?
- Does it conflict with an existing MasterVisuals rule or the v3.1 non-negotiables?
- Is the implementation mechanism actually inspected, or is it clearly marked as a hypothesis?

## Snapshot-level completion status

Do not change this guide to VERIFIED until all ten actual screenshot files are inspected, every snapshot maps to a valid finding or reasoned `NO_SEPARATE_FINDING`, the findings map to exact skill rules, and the structural audit passes.
