# 13 — Stripe | Site-specific UX evidence guide

> **Status:** PENDING — inspection prompts only; no screenshot-specific findings are asserted.  
> **Canonical target:** https://stripe.com/  
> **Category:** SaaS / developer platform

## Why this site is in the research set

Use this study to investigate the experience-design problems typical of **SaaS / developer platform**. Do not assume the site implements any of the patterns below until the screenshots or interactions prove it.

## Site-specific inspection questions

1. How are different buyer and developer journeys segmented?
2. How do product demonstrations, proof, docs, and pricing support evaluation?
3. How does navigation scale without overwhelming the first decision?

## Targeted investigation checklist

- Trace distinct routes for developers, buyers, and business decision-makers; note where the page asks visitors to self-segment.
- Inspect how product demos, technical documentation, proof, pricing, and contact/sales paths support evaluation.
- Do not equate animated product artwork with an actual working product demo; test demo controls separately.

## Ten-snapshot paired inspection map

The capture registry assigns five desktop/mobile pairs. The region label and actual visible content in `capture_metadata.json` override these intended roles if they differ.

| Pair | Desktop | Mobile | Intended region | This site's UX questions |
|---|---|---|---|---|
| P01 | `S01` | `S06` | Opening / hero | Trace distinct routes for developers, buyers, and business decision-makers; note where the page asks visitors to self-segment. |
| P02 | `S02` | `S07` | Upper content | Inspect how product demos, technical documentation, proof, pricing, and contact/sales paths support evaluation. |
| P03 | `S03` | `S08` | Main content | How are different buyer and developer journeys segmented? |
| P04 | `S04` | `S09` | Lower content / conversion | How do product demonstrations, proof, docs, and pricing support evaluation? |
| P05 | `S05` | `S10` | Footer / end state | Do not equate animated product artwork with an actual working product demo; test demo controls separately. |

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
