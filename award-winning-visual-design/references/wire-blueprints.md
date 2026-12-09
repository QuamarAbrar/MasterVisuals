# Wire-Level DOM & CSS Architecture Blueprints

Reference the rendered screenshots in `assets/plates/` and wire components using these exact structural patterns—never generic card/badge wrappers.

---

## Pattern 1: Cardless Hairline Ledger (Replaces 3-Card Feature Grids)
*Visual Reference: `assets/plates/plate-04-anti-card-ledger.png` (Right Side)*

Use a `4fr / 8fr` asymmetric split with a sticky left header and a `1px` hairline-separated ledger on the right. Zero rounded boxes, zero icon tiles, zero pill badges:

```html
<section class="studio-section">
  <div class="split-editorial">
    <header class="sticky-rail">
      <span class="index-tag">01 // CAPABILITIES</span>
      <h2 class="display-title">Deterministic Settlement.</h2>
      <p class="lede">Direct merchant routing without intermediary escrow delays.</p>
    </header>

    <div class="hairline-ledger" role="list">
      <article class="ledger-row" role="listitem">
        <span class="row-num">01</span>
        <div class="row-body">
          <h3>Instant Razorpay Split</h3>
          <p>T+0 webhook reconciliation with cryptographic ledger proofs.</p>
        </div>
        <span class="row-arrow" aria-hidden="true">↗</span>
      </article>
      <!-- Repeat rows separated strictly by 1px top/bottom borders -->
    </div>
  </div>
</section>
```

```css
.split-editorial {
  display: grid;
  grid-template-columns: minmax(260px, 4fr) minmax(0, 8fr);
  gap: clamp(2.5rem, 6vw, 6rem);
  align-items: start;
}
.sticky-rail { position: sticky; top: 6rem; }
.index-tag {
  display: block;
  font-family: var(--font-mono);
  font-size: 0.75rem;
  letter-spacing: 0.12em;
  color: var(--brand-accent);
  margin-bottom: 1rem;
}
.ledger-row {
  display: grid;
  grid-template-columns: 3.5rem 1fr auto;
  gap: 1.5rem;
  align-items: baseline;
  padding: 2rem 0;
  border-top: 1px solid var(--border-hairline);
  transition: transform 280ms cubic-bezier(0.16, 1, 0.3, 1);
}
.ledger-row:last-child { border-bottom: 1px solid var(--border-hairline); }
.ledger-row:hover { transform: translateX(10px); }
.row-num { font-family: var(--font-mono); font-variant-numeric: tabular-nums; color: var(--brand-accent); }
```

---

## Pattern 2: `[ ]` Corner-Bracket Telemetry Cell (Replaces Rounded Stat Cards)
*Visual Reference: `assets/plates/plate-01-split-generative-hud.png` (Bottom Left)*

Never wrap KPIs in rounded cards with drop shadows. Use subtle tinted wells framed by `8px × 8px` corner L-brackets:

```html
<div class="bracket-cell">
  <span class="corner tl"></span><span class="corner tr"></span>
  <span class="corner bl"></span><span class="corner br"></span>
  <strong class="metric-val">0.01ms</strong>
  <span class="metric-lbl">SYNC LATENCY</span>
</div>
```

```css
.bracket-cell {
  position: relative;
  padding: 1.25rem 1rem;
  background: color-mix(in oklch, var(--ink-primary) 4%, transparent);
}
.bracket-cell .corner {
  position: absolute;
  width: 8px;
  height: 8px;
  border-color: var(--ink-primary);
  border-style: solid;
  pointer-events: none;
}
.corner.tl { top: 0; left: 0; border-width: 1.5px 0 0 1.5px; }
.corner.tr { top: 0; right: 0; border-width: 1.5px 1.5px 0 0; }
.corner.bl { bottom: 0; left: 0; border-width: 0 0 1.5px 1.5px; }
.corner.br { bottom: 0; right: 0; border-width: 0 1.5px 1.5px 0; }
.metric-val { display: block; font-size: 1.75rem; font-variant-numeric: tabular-nums; }
.metric-lbl { font-family: var(--font-mono); font-size: 0.6875rem; letter-spacing: 0.1em; opacity: 0.7; }
```

---

## Pattern 3: `100dvh` Bottom-Left Anchored Opening Shot
*Visual Reference: `assets/plates/plate-02-cinematic-opening-shot.png`*

```css
.opening-shot {
  position: relative;
  min-height: 100dvh;
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  padding: clamp(2rem, 5vw, 4.5rem);
  overflow: hidden;
}
.opening-shot::after {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, var(--bg-dark) 14%, transparent 68%);
  pointer-events: none;
}
.hero-content { position: relative; z-index: 2; max-width: 58rem; }
.hero-kicker {
  font-family: var(--font-sans);
  font-weight: 700;
  font-size: clamp(1.25rem, 2.4vw, 2rem);
  letter-spacing: -0.02em;
  text-transform: uppercase;
}
.hero-drama {
  font-family: var(--font-serif);
  font-style: italic;
  font-weight: 400;
  font-size: clamp(3.5rem, 8.5vw, 7.25rem);
  line-height: 0.95;
  letter-spacing: -0.03em;
}
```

---

## Pattern 4: Editorial Arched Frame + Offset Caption Plate
*Visual Reference: `assets/plates/plate-03-architectural-atelier.png`*

```css
.editorial-figure { position: relative; }
.editorial-arch-img {
  width: 100%;
  aspect-ratio: 3 / 4;
  object-fit: cover;
  border-radius: 200px 2px 2px 2px;
  filter: grayscale(80%) sepia(15%) hue-rotate(345deg) contrast(1.08);
  transition: filter 450ms cubic-bezier(0.16, 1, 0.3, 1);
}
.editorial-figure:hover .editorial-arch-img { filter: grayscale(15%) contrast(1.04); }
.offset-caption-plate {
  position: relative;
  margin-top: -4.5rem;
  margin-left: auto;
  margin-right: -2rem;
  width: min(82%, 20rem);
  padding: 1.5rem;
  background: var(--surface-card);
  border: 1px solid var(--border-hairline);
}
```
