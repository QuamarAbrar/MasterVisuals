# Atomic Component & Motion Reverse-Engineering Blueprint

Every section of an award-winning page is engineered as a mechanical assembly. Follow these exact structural, DOM, and physics specifications.

---

## 1. Global Atmosphere & Surface Physics
- **Analogue Grain Overlay:** Prevent sterile flat CSS fills by mounting a fixed pointer-events-none overlay at `z-index: 9999`:
  ```css
  .grain-overlay {
    position: fixed; inset: 0; pointer-events: none; z-index: 9999; opacity: 0.04;
    background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
  }
  ```
- **Architectural Drafting Lines:** For editorial or technical layouts, span 4–5 vertical `1px` hairlines (`--border-hairline`) across the viewport container and animate `scaleY(0) -> scaleY(1)` with `transform-origin: top` on initial load.

---

## 2. Navigation Architecture ("The Morphing Floating Island")
- **Geometry:** `position: fixed; top: 1.25rem; left: 50%; transform: translateX(-50%);` pill container (`border-radius: 9999px`), max-width `720px`, padding `0.5rem 0.75rem 0.5rem 1.5rem`.
- **State Transition:**
  - *Hero Top:* Transparent background, light ink, no border.
  - *Scrolled (`> 80px` via `IntersectionObserver` or `ScrollTrigger`):* `background: color-mix(in oklch, var(--bg-base) 72%, transparent); backdrop-filter: blur(20px); border: 1px solid var(--border-hairline);` with smooth `280ms cubic-bezier(0.16, 1, 0.3, 1)` transition.
- **Contents:** Brand wordmark (left), 3–4 links (center, optionally prefixed with `//` in technical presets), and 1 high-contrast pill CTA (right).

---

## 3. Hero Section Archetypes

### Archetype 1: Cinematic Full-Bleed Opening Shot (`100dvh`)
- **Canvas:** Full-bleed atmospheric photography or shader with a directional gradient scrim (`linear-gradient(to top, var(--bg-dark) 12%, transparent 65%)`) guaranteeing >= 7:1 text contrast.
- **Asymmetric Anchor:** Push content to the **bottom-left third** (`flex items-end pb-16 md:pb-24`).
- **Typographic Scale Jump:** Line 1 in tight bold Sans (`clamp(1.75rem, 3vw, 2.75rem)`); Line 2 in massive Italic Serif (`clamp(3.75rem, 8.5vw, 7.5rem)`, `line-height: 0.96`).
- **Entrance Choreography:** Staggered `y: 36 -> 0`, `opacity: 0 -> 1`, `duration: 0.9s`, `stagger: 0.08s`, `ease: "power3.out"`.

### Archetype 2: 50/50 Vertical Split Generative Canvas (`100vw × 100vh`)
- **Grid:** Two equal panes divided by a `1px` vertical hairline (`--border-hairline`).
- **Left Pane (Editorial & Telemetry):** Faint procedural isometric grid (`opacity: 0.08`), headline, concise monospace description (`max-width: 52ch`), dual buttons (bracketed frosted button + solid dark primary CTA), and a bottom-anchored row of 4 metric cells framed in `[ ]` corner brackets.
- **Right Pane (Procedural `<canvas>` & HUD):** Live 60fps particle/field simulation with 3–4 floating HUD callouts (`backdrop-filter: blur(12px)`, `[ ]` corner brackets) connected to exact canvas coordinates via `1px` SVG leader lines ending in `3px` target dots.

---

## 4. Signature Interactive Controls

### A. Sliding-Fill Magnetic Button
- **DOM:** `<button class="btn-magnetic"><span class="btn-fill"></span><span class="btn-label">Book Mapping Call</span></button>`
- **Physics:**
  - Hover scale: `scale(1.03)` with `transition: transform 320ms cubic-bezier(0.25, 0.46, 0.45, 0.94)`.
  - Sliding `<span>` layer translates from `translateY(102%)` to `translateY(0%)` with `overflow: hidden` on parent.
  - Magnetic pull (desktop pointer): Track `clientX/Y` relative to `getBoundingClientRect()` center and displace button `translate(dx * 0.22, dy * 0.22)` via `gsap.quickTo`, snapping back on `mouseleave`.

### B. `[ ]` Precision Corner-Bracket Frame
Draw 4 crisp `8px × 8px` corner L-brackets (`1px solid`) using CSS pseudo-elements or 4 absolute corner spans instead of heavy full-box borders—creating aerospace/CAD precision without visual clutter.

---

## 5. Features Section: "Interactive Functional Artifacts"
Never render static icon + title + paragraph marketing boxes. Build **3 live software micro-UIs** tied to the user's 3 value propositions:

1. **Artifact 1 — Diagnostic Stack Shuffler:** 3 layered cards cycling vertically every `3000ms` (`array.unshift(array.pop())`) using spring physics (`cubic-bezier(0.34, 1.56, 0.64, 1)`), displaying live status badges and domain metrics.
2. **Artifact 2 — Live Telemetry Typewriter:** Monospace terminal feed with a pulsing status dot (`Live Stream`), typing realistic domain events character-by-character with a blinking accent cursor.
3. **Artifact 3 — Automated Protocol Scheduler:** Interactive weekly/matrix grid (`S M T W T F S`) where a scripted SVG pointer glides to a cell, triggers a `scale(0.94)` click state, toggles an active accent state, and clicks `Commit` in a seamless loop (pausing cleanly when the user hovers to interact manually).

---

## 6. Manifesto & Sticky Stacking Protocol
- **Philosophy Contrast Section:** Full-width dark surface with subtle parallax texture (`opacity: 0.12`). Two high-contrast statements revealed line-by-line via `ScrollTrigger`:
  - Muted smaller premise: *"Most [industry] settles for: [status quo]."*
  - Massive italic serif counter-thesis: *"We engineer: [differentiated truth]."*
- **Sticky Stacking Archive (3 Steps):**
  - 3 full-viewport panels pinned sequentially via `ScrollTrigger` (`pin: true`, `scrub: true`).
  - As Panel N+1 enters, Panel N recedes smoothly (`scale: 0.92`, `opacity: 0.45`, `filter: blur(12px)`).
  - Each panel pairs step telemetry (`01 / 03`), crisp title, and a bespoke lightweight `<svg>`/`<canvas>` kinetic diagram (rotating orbital rings, scanning laser grid, or `stroke-dashoffset` waveform).

---

## 7. Motion Physics & Performance Standards
- **Easing Lexicon:**
  - Entrances & Reveals: `power3.out` / `power4.out` (`cubic-bezier(0.16, 1, 0.3, 1)`), `0.65s–0.95s`.
  - Interactive Detents: `0.18s–0.28s`, `active` press `scale(0.98)`.
  - Continuous Ambient Motion: `linear` or slow `sine.inOut` (`12s–24s` rotation cycles).
  - Banned: `bounce`, `elastic`, and sluggish `> 1.2s` UI transitions.
- **Lifecycle Safety:** Always wrap GSAP animations in `gsap.context(() => { ... }, containerRef)` and return `() => ctx.revert()`. Disable custom cursors and hover-follow image previews on `@media (hover: none), (pointer: coarse)`.
