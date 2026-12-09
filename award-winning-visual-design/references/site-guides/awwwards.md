# 19 — Awwwards | Site-specific UX evidence guide

> **Status:** PENDING — inspection prompts only; no screenshot-specific findings are asserted.  
> **Canonical target:** https://www.awwwards.com/  
> **Category:** award / discovery platform

## Why this site is in the research set

Use this study to investigate the experience-design problems typical of **award / discovery platform**. Do not assume the site implements any of the patterns below until the screenshots or interactions prove it.

## Site-specific inspection questions

1. How are winners, nominees, collections, and categories distinguished?
2. How do filters, cards, and metadata support scanning and comparison?
3. How does a visitor move from discovery to a project's live site?

## Targeted investigation checklist

- Distinguish awards, nominees, collections, categories, and editorial content in the information architecture.
- Inspect the metadata needed to compare projects: award, date, category, creator, and live-site entry.
- Check filters, pagination/infinite scroll, and preservation of filter state when opening a project.

## Ten-snapshot paired inspection map

The capture registry assigns five desktop/mobile pairs. The region label and actual visible content in `capture_metadata.json` override these intended roles if they differ.

| Pair | Desktop | Mobile | Intended region | This site's UX questions |
|---|---|---|---|---|
| P01 | `S01` | `S06` | Opening / hero | Distinguish awards, nominees, collections, categories, and editorial content in the information architecture. |
| P02 | `S02` | `S07` | Upper content | Inspect the metadata needed to compare projects: award, date, category, creator, and live-site entry. |
| P03 | `S03` | `S08` | Main content | How are winners, nominees, collections, and categories distinguished? |
| P04 | `S04` | `S09` | Lower content / conversion | How do filters, cards, and metadata support scanning and comparison? |
| P05 | `S05` | `S10` | Footer / end state | Check filters, pagination/infinite scroll, and preservation of filter state when opening a project. |

## Promotion into MasterVisuals

Use the screenshot IDs above as evidence anchors, not as proof by themselves. For every finding, keep **Observed → Interpretation → Implementation rule** separate, cite exact IDs, specify constraints and failure modes, and map the rule to an exact skill file.

### Candidate destinations (not findings)

- `references/wire-blueprints.md`
- `references/component-and-motion-anatomy.md`
- `references/anti-slop-matrix.md`

### Questions before accepting a reusable rule

- Is the pattern directly visible or interaction-tested in the cited evidence?
- Does it solve a transferable user problem, rather than copy this brand's surface styling?
- Does it preserve keyboard/touch parity, reduced-motion behavior, responsiveness, and readable content?
- Does it conflict with an existing MasterVisuals rule or the v3.1 non-negotiables?
- Is the implementation mechanism actually inspected, or is it clearly marked as a hypothesis?

## Snapshot-level completion status

Do not change this guide to VERIFIED until all ten actual screenshot files are inspected, every snapshot maps to a valid finding or reasoned `NO_SEPARATE_FINDING`, the findings map to exact skill rules, and the structural audit passes.
