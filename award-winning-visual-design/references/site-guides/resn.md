# 07 — Resn | Site-specific UX evidence guide

> **Status:** PENDING — inspection prompts only; no screenshot-specific findings are asserted.  
> **Canonical target:** https://resn.co.nz/  
> **Category:** creative studio / experimental

## Why this site is in the research set

Use this study to investigate the experience-design problems typical of **creative studio / experimental**. Do not assume the site implements any of the patterns below until the screenshots or interactions prove it.

## Site-specific inspection questions

1. How are experimental interactions introduced and exited?
2. How does navigation remain findable inside a non-standard visual system?
3. How are performance and user control balanced with rich media?

## Targeted investigation checklist

- For each novel interaction, document entry cue, user control, feedback, exit, and recovery.
- Check navigation persistence and orientation across experimental scenes.
- Test performance and reduced-motion behavior; record any user control that prevents forced spectacle.

## Ten-snapshot paired inspection map

The capture registry assigns five desktop/mobile pairs. The region label and actual visible content in `capture_metadata.json` override these intended roles if they differ.

| Pair | Desktop | Mobile | Intended region | This site's UX questions |
|---|---|---|---|---|
| P01 | `S01` | `S06` | Opening / hero | For each novel interaction, document entry cue, user control, feedback, exit, and recovery. |
| P02 | `S02` | `S07` | Upper content | Check navigation persistence and orientation across experimental scenes. |
| P03 | `S03` | `S08` | Main content | How are experimental interactions introduced and exited? |
| P04 | `S04` | `S09` | Lower content / conversion | How does navigation remain findable inside a non-standard visual system? |
| P05 | `S05` | `S10` | Footer / end state | Test performance and reduced-motion behavior; record any user control that prevents forced spectacle. |

## Promotion into MasterVisuals

Use the screenshot IDs above as evidence anchors, not as proof by themselves. For every finding, keep **Observed → Interpretation → Implementation rule** separate, cite exact IDs, specify constraints and failure modes, and map the rule to an exact skill file.

### Candidate destinations (not findings)

- `references/component-and-motion-anatomy.md`
- `references/anti-slop-matrix.md`
- `references/aesthetic-presets.md`

### Questions before accepting a reusable rule

- Is the pattern directly visible or interaction-tested in the cited evidence?
- Does it solve a transferable user problem, rather than copy this brand's surface styling?
- Does it preserve keyboard/touch parity, reduced-motion behavior, responsiveness, and readable content?
- Does it conflict with an existing MasterVisuals rule or the v3.1 non-negotiables?
- Is the implementation mechanism actually inspected, or is it clearly marked as a hypothesis?

## Snapshot-level completion status

Do not change this guide to VERIFIED until all ten actual screenshot files are inspected, every snapshot maps to a valid finding or reasoned `NO_SEPARATE_FINDING`, the findings map to exact skill rules, and the structural audit passes.
