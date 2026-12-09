# 01 — Lando Norris | Site-specific UX evidence guide

> **Status:** PENDING — inspection prompts only; no screenshot-specific findings are asserted.  
> **Canonical target:** https://landonorris.com/  
> **Category:** personal-brand / sport

## Why this site is in the research set

Use this study to investigate the experience-design problems typical of **personal-brand / sport**. Do not assume the site implements any of the patterns below until the screenshots or interactions prove it.

## Site-specific inspection questions

1. How quickly does the opening view establish person, tone, and current priority?
2. How do editorial storytelling, career proof, and external destinations relate?
3. Which motion cues guide attention and which need an accessible alternative?

## Targeted investigation checklist

- Distinguish athlete identity, editorial narrative, commercial partner placements, and external destinations; note hierarchy rather than assuming which audience dominates.
- Record how career proof, chronology, media, and current updates are linked. Check whether a visitor can reach a relevant destination without consuming the whole story.
- For motion cues, capture a separate recording before describing timing, easing, trigger, or scroll lock.

## Ten-snapshot paired inspection map

The capture registry assigns five desktop/mobile pairs. The region label and actual visible content in `capture_metadata.json` override these intended roles if they differ.

| Pair | Desktop | Mobile | Intended region | This site's UX questions |
|---|---|---|---|---|
| P01 | `S01` | `S06` | Opening / hero | Distinguish athlete identity, editorial narrative, commercial partner placements, and external destinations; note hierarchy rather than assuming which audience dominates. |
| P02 | `S02` | `S07` | Upper content | Record how career proof, chronology, media, and current updates are linked. Check whether a visitor can reach a relevant destination without consuming the whole story. |
| P03 | `S03` | `S08` | Main content | How quickly does the opening view establish person, tone, and current priority? |
| P04 | `S04` | `S09` | Lower content / conversion | How do editorial storytelling, career proof, and external destinations relate? |
| P05 | `S05` | `S10` | Footer / end state | For motion cues, capture a separate recording before describing timing, easing, trigger, or scroll lock. |

## Promotion into MasterVisuals

Use the screenshot IDs above as evidence anchors, not as proof by themselves. For every finding, keep **Observed → Interpretation → Implementation rule** separate, cite exact IDs, specify constraints and failure modes, and map the rule to an exact skill file.

### Candidate destinations (not findings)

- `references/wire-blueprints.md`
- `references/aesthetic-presets.md`
- `references/component-and-motion-anatomy.md`

### Questions before accepting a reusable rule

- Is the pattern directly visible or interaction-tested in the cited evidence?
- Does it solve a transferable user problem, rather than copy this brand's surface styling?
- Does it preserve keyboard/touch parity, reduced-motion behavior, responsiveness, and readable content?
- Does it conflict with an existing MasterVisuals rule or the v3.1 non-negotiables?
- Is the implementation mechanism actually inspected, or is it clearly marked as a hypothesis?

## Snapshot-level completion status

Do not change this guide to VERIFIED until all ten actual screenshot files are inspected, every snapshot maps to a valid finding or reasoned `NO_SEPARATE_FINDING`, the findings map to exact skill rules, and the structural audit passes.
