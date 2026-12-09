# Finding-to-Skill Destination Map

Use this routing matrix when a case-study observation is promoted into MasterVisuals. Every finding should target one precise destination and state the exact rule to add, amend, or reject. Do not write vague summaries that cannot be implemented.

| Observed UX domain | Preferred destination | What belongs there |
|---|---|---|
| Page composition, content order, navigation, sticky rails, section rhythm, responsive structure | `references/wire-blueprints.md` | Structural patterns with semantic markup, responsive rules, and when the layout is appropriate. |
| Type scale, typographic pairing, optical hierarchy, palette, neutral ramps, contrast, image treatment | `references/aesthetic-presets.md` | Coherent visual systems and tokens; include brand/context boundaries. |
| Menus, tabs, filters, accordions, cursor response, scroll choreography, micro-interactions, 3D/WebGL, motion lifecycle | `references/component-and-motion-anatomy.md` | State models, event behavior, performance, cleanup, touch/keyboard parity, and reduced-motion behavior. |
| Repeated weak patterns, accessibility failures, misleading affordances, visual clichés, unnecessary complexity | `references/anti-slop-matrix.md` | A specific anti-pattern, why it harms UX, detection signal, and preferred alternative. |
| Prompting, tool orchestration, reference selection, build/QA sequence | `references/master-prompts.md` | A repeatable execution step or decision protocol, not an isolated visual preference. |
| Novel pattern that does not fit any module above | `references/patterns/<short-pattern-name>.md` | A standalone pattern specification with evidence, constraints, implementation, and failure modes. |

## Promotion criteria

1. The observed behavior/pattern is cited to exact screenshot or interaction IDs.
2. The rule is transferable beyond the source brand and explains its applicability conditions.
3. The destination file does not already contain an equivalent or contradictory rule.
4. The implementation rule includes responsive and accessibility behavior where relevant.
5. Any implementation or motion mechanism that was not inspected is explicitly labelled a hypothesis.
6. Existing MasterVisuals v3.1 non-negotiables remain intact. A source-site pattern does not override them automatically.

## Finding record requirement

Each finding in `ANALYSIS.md` must include `Finding ID`, `Evidence IDs`, `Skill destination`, and `Skill rule to add / amend / reject`. The screenshot record for every image must refer to one or more Finding IDs or explain `NO_SEPARATE_FINDING: reason`.
