# Evidence-Mapped UX Case Studies

The evidence-led method converts actual website captures into traceable design-engineering knowledge. It requires every screenshot to have an individual observation record and every reusable finding to map to a concrete skill destination and implementation rule.

- Start with `site-specific-ux-mapping-guide.md`, then read the matching `site-guides/<site-slug>.md` (the registry and worklist point to each guide).
- Capture ten genuine desktop/mobile viewport screenshots per target with `scripts/capture_sites.py` (five responsive pairs).
- Review every PNG and complete `ANALYSIS.md` and `SNAPSHOT_MAP.md`.
- Map each screenshot to one or more `Fxx` findings, or explicitly document `NO_SEPARATE_FINDING: reason`.
- Map every finding to an exact `references/...` destination and an actionable rule to add, amend, or reject.
- Use `interaction-test-protocol.md` for menus, tabs, forms, hover, keyboard, motion, reduced-motion, and accessibility testing; record those as `Ixx` / `Mxx` evidence.
- Run `python3 scripts/audit_case_studies.py <site-folder> --skill-root .` before marking the study `VERIFIED`.

The capture-kit target registry and the handover's v3.1 case-study roster are separate source sets. Neither a capture script nor an award claim substitutes for screenshot evidence. Static images do not prove motion or interaction behavior.
