# Interaction, Motion, and Accessibility Evidence Protocol

This protocol complements the ten still screenshots. Use it whenever a proposed UX finding depends on behavior rather than a static appearance.

## Evidence IDs

- `S01`–`Snn`: still screenshots.
- `I01`–`Inn`: discrete interaction-state captures or test records.
- `M01`–`Mnn`: motion recordings or timing/scroll traces.

Keep each evidence item in the case-study directory and list its file, timestamp, viewport, browser, initial state, action, observed result, and SHA-256 hash in the `interaction_evidence` array of `capture_metadata.json`. Example entry:

```json
{
  "id": "I01",
  "kind": "interaction",
  "file": "interactions/I01-navigation-open.png",
  "sha256": "<64-character SHA-256 of the exact file>",
  "size_bytes": 48213,
  "action": "Activated the primary navigation menu with Enter",
  "initial_state": "Page loaded at the desktop opening state",
  "observed_result": "Menu panel became visible and keyboard focus moved into the first menu item",
  "viewport": {"width": 1440, "height": 900},
  "captured_at_utc": "2026-12-10T00:00:00Z",
  "browser": "Chromium <version>"
}
```

Use `kind: "motion"` and an `Mxx` ID for video/trace files. The metadata values above are illustrative; replace the sample hash, size, result, date, and browser with the actual capture values. Never use a screenshot ID as proof of an event that happened between frames.

## Safe interaction sequence

1. Record the default state before interaction.
2. Identify one control and state the user's likely goal.
3. Test one action at a time: click/tap, keyboard activation, hover where relevant, Escape/close, back navigation, and focus restoration.
4. Capture the resulting state and write down what changed, what stayed stable, and how the user can recover or exit.
5. Repeat at desktop and mobile widths where the interaction materially changes.
6. Record failures, loading states, empty states, disabled states, and errors when they are reachable without destructive side effects.

Do not submit real payment, checkout, account creation, contact, or authentication forms with live data. Do not purchase, send messages, create accounts, or alter real user content. Stop before irreversible actions; describe the boundary in the study.

## Component-specific checks

| Component | Actions to inspect | Evidence to record |
|---|---|---|
| Navigation / mega-menu | Open, keyboard focus, Escape, follow a link, back | Trigger, menu position, active state, focus order, close behavior, destination |
| Tabs / segmented views | Select each tab with pointer and keyboard | Selected state, panel swap, URL/history change, focus handling |
| Accordion / disclosure | Expand, collapse, expand another item | Single/multi-open model, icon/state feedback, content reflow |
| Carousel / slider | Next, previous, swipe, keyboard, boundary | Position indicator, wrap/clamp behavior, reduced-motion alternative |
| Filter / search | Enter query, select filter, clear/reset | Applied state, result count, no-results behavior, filter persistence |
| Modal / drawer | Open, dismiss, Escape, backdrop, return focus | Initial focus, containment, dismissal, scroll lock, focus restoration |
| Form | Focus, validation, invalid input, required fields, safe test submission only | Labels, errors, field persistence, status announcement, success/error feedback |
| Scroll / sticky element | Scroll across thresholds, reverse scroll, resize | Trigger threshold, persistence, overlap, layout shift, exit conditions |
| 3D / canvas experience | Discover controls, keyboard/touch, pause, alternate content | Control discoverability, task access, fallback, performance, reduced motion |

## Motion evidence

For each motion claim, record:

- trigger: load, hover, click, scroll threshold, pointer position, or state change;
- animated property: transform, opacity, clip, path, camera, or other observed property;
- direction and approximate duration;
- easing only when measured or confidently observed; otherwise mark unknown;
- interruptibility, reversal, repeat behavior, and whether motion blocks content access;
- reduced-motion response and a non-animated content path;
- device/performance conditions.

A single PNG can describe one visual state, not duration, easing, trigger, or motion continuity. For timing claims, use a screen recording with a known frame rate or a browser trace.

## Accessibility evidence

Separate visual signals from actual tests. A screenshot may reveal low contrast, tiny text, clipped content, or ambiguous affordance. It cannot prove keyboard operability, semantic structure, screen-reader labels, focus order, or WCAG conformance.

Where possible, record:

- full keyboard traversal, visible focus, and logical focus order;
- activation with Enter/Space and dismissal with Escape;
- zoom/reflow at 200% and narrow viewport behavior;
- reduced-motion preference and whether animation can be paused;
- form labels, instructions, validation, and status/error announcements;
- semantic roles/names/states through DOM inspection and an assistive-technology check.

## Finding promotion

Promote an interaction pattern to MasterVisuals only when the finding cites its `Ixx`/`Mxx` evidence, states the environment and test method, and explains how keyboard, touch, reduced-motion, and failure states should work. If only a screenshot exists, scope the rule to visual composition and mark interaction behavior unverified.
