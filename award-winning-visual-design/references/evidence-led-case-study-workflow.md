# Evidence-Led UX Case Study Workflow

## Purpose

Convert real website screenshots and interaction recordings into traceable UX knowledge that can be reused by MasterVisuals. This workflow supplements the existing v3.1 craft rules; it does not relax or replace them.

## 1. Source and evidence intake

Before analyzing a site, inventory the actual source material. Record canonical and final URL, UTC capture time, browser/version, viewport, device scale factor, scroll position, page title, page state, and screenshot filename. Verify the archive contents. A capture script, manifest template, award listing, search result, or case-study description is not a screenshot.

For each image, assign a stable ID (`S01`, `S02`, …) and inspect the pixels. For each video, recording, or live interaction, assign a separate ID (`I01`, `M01`, …). Never cite a screenshot as proof of hover behavior, easing, timing, keyboard behavior, DOM semantics, or screen-reader output.

## 2. Minimum coverage

The default site pack is at least 10 screenshots: five desktop and five mobile. Prefer the same five page regions on both devices: opening/hero, early content, mid-page proof/feature section, lower-page conversion content, and footer/end state. If the site is a one-screen experience, use distinct viewport variants and label them as such; do not pretend they represent different content sections.

Ten screenshots do not equal ten interaction states. Add interaction captures or browser logs when interaction behavior matters. Capture meaningful states such as menu open, form error, selected tab, filter applied, expanded accordion, modal open, loading, empty, success, and error states where relevant.

## 3. Screenshot-by-screenshot inspection

Use `interaction-test-protocol.md` for all actions, motion, and accessibility tests. Record those as interaction (`Ixx`) or motion (`Mxx`) evidence rather than inferring them from still images.

Every screenshot gets an individual record. Inspect:

1. **Composition and crop:** viewport, page region, sticky/fixed layers, clipping, overlays, and the relationship between foreground and background.
2. **Information architecture:** navigation model, section sequence, content grouping, wayfinding, and the relationship between global and local navigation.
3. **Hierarchy:** first fixation point, headline/subhead/proof/action order, scale contrast, alignment, whitespace, and visual grouping.
4. **Typography:** actual family only when verified; otherwise describe visible form. Record size hierarchy, weight, line length, line-height, wrapping, and language/script behavior.
5. **Color and material:** surface roles, tonal hierarchy, contrast, borders, shadows, image treatment, and any grain/blur/gradient.
6. **Controls and affordance:** visible CTA, link, field, tab, filter, menu, cursor cue, labels, states, and expected next action. Mark behavior as untested until interacted with.
7. **Responsive adaptation:** order, visibility, collapse, density, touch affordance, type scale, image cropping, and sticky behavior changes between paired shots.
8. **Accessibility evidence:** visible contrast and text size can be noted as signals, not certifications. Keyboard, focus, semantics, zoom, reduced motion, and screen-reader support require separate tests.
9. **Conversion and trust:** promise, proof, objections, pricing, risk reversal, trust cues, CTA cadence, and friction.
10. **Engineering hypothesis:** DOM/CSS/JS implementation ideas must be marked as hypotheses unless inspected in source or DOM.

## 4. Separate observation, interpretation, and implementation

Every finding must keep three layers distinct:

- **Observed:** literally visible or interaction-tested; cite exact evidence IDs.
- **Interpretation:** why the design may support comprehension, confidence, navigation, or conversion. Use qualified language when causality is unproven.
- **Implementation rule:** reusable engineering/design guidance with conditions, constraints, accessibility behavior, and failure modes.

Do not turn a single visual choice into a universal rule. Explain when not to reuse it.

## 5. Map every observation into the skill

Each case-study finding must include:

- stable `Finding ID` (`F01`, `F02`, …);
- screenshot/interaction evidence IDs;
- **Skill destination**: one existing reference path or a new narrow pattern reference;
- **Skill rule**: the exact reusable rule to add, amend, or reject;
- applicability conditions and failure mode;
- confidence and verification method.

Valid destinations include the existing `references/aesthetic-presets.md`, `references/wire-blueprints.md`, `references/component-and-motion-anatomy.md`, `references/anti-slop-matrix.md`, and `references/master-prompts.md`, plus a clearly named new file under `references/patterns/` when a pattern does not fit an existing module. Do not create duplicate or contradictory rules. Keep the established v3.1 non-negotiables intact unless the user explicitly approves a change.

Every screenshot record must link to one or more finding IDs, or state `NO_SEPARATE_FINDING` with a reason (for example: a paired responsive confirmation, a repeated region, or a capture that adds no distinct UX lesson). This makes coverage auditable without inventing a separate principle for every image.

## 6. Evidence and confidence labels

- `high`: directly shown across multiple relevant captures or independently interaction-tested.
- `medium`: directly visible once or supported by a clear but incomplete sequence.
- `low`: plausible interpretation, uncertain implementation mechanism, or indirect evidence.

Study status:
- `VERIFIED`: all provided images inspected; every image mapped; findings cite valid IDs; responsive differences reviewed; skill destinations and exact rules recorded; required audit passes; known gaps are explicit.
- `PARTIAL`: some screenshots, interaction states, URLs, or checks are missing or blocked. Conclusions remain scoped to evidence.
- `PENDING`: no inspectable images/recordings or analysis yet.

Never promote a `PENDING` or `PARTIAL` study to `VERIFIED` because a site is famous, awarded, or described in a handover.

## 7. QA gate

Run:

```bash
python3 scripts/audit_case_studies.py <case-study-folder>
```

The script checks screenshot integrity, IDs, one-to-one image records, valid cross-references, skill mapping fields, and unresolved placeholders. A passing structural audit does not prove that the human interpretation is correct; a reviewer must still inspect the pixels and interaction evidence.
