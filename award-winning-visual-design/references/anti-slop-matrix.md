# 80-Rule Anti-Slop Supremacy Matrix

Audit every design decision, stylesheet, component tree, and copy block against these 80 failure modes common in generic AI-generated interfaces.

---

## Category I: Color & Surface Slop (Rules 1–16)
1. **No Raw `#000000` or `#FFFFFF`:** Always use hue-tinted OKLCH neutrals (`C = 0.004–0.012`).
2. **No Purple-to-Blue SaaS Gradients:** Strictly forbid `#6366F1 -> #A855F7` hero backgrounds, buttons, or glows.
3. **No Dark-Mode Neon Halos:** Ban `box-shadow: 0 0 24px rgba(0, 255, 255, 0.45)` outer glows.
4. **No `background-clip: text` Rainbow Headlines:** Reserve subtle metallic gradients only for monochrome chrome presets.
5. **No Muddy 4-Color Badge Rainbows:** Never scatter green, blue, purple, and orange pill tags on the same screen.
6. **No Low-Contrast Gray-on-Tint Text:** Never place `#888888` body copy over colored or dark-tinted cards; enforce >= 4.5:1 contrast.
7. **No Unmotivated Glassmorphism:** Never apply `backdrop-filter: blur()` to standard content cards; reserve blur for floating navbars, modals, and HUD overlays over live motion.
8. **No Flat Un-Textured Plastic Dark Modes:** Add subtle grain or `1px` structural hairlines so dark surfaces feel architectural.
9. **No Over-Saturated Primary Backgrounds:** Keep large surface fills low-chroma (`C <= 0.02`); save high chroma for the `10%` accent.
10. **No Harsh Pure-White Cards on Dark Backgrounds:** Maintain cohesive light-or-dark polarity within a surface tier unless executing a deliberate editorial split.
11. **No Random Drop Shadows:** Replace muddy `box-shadow: 0 10px 30px rgba(0,0,0,0.15)` with crisp `1px` hairlines or layered multi-stop ambient shadows (`0 1px 2px`, `0 8px 24px`).
12. **No Unstyled Browser Selection:** Always theme `::selection` to match the brand accent and ink.
13. **No Default Blue Focus Outlines:** Style `:focus-visible` with a `2px` solid accent ring and `2px` offset.
14. **No Clashing Image Temperatures:** Apply unified CSS tonal grading or curated Unsplash mood queries so photography harmonizes with the palette.
15. **No Gradient Borders Everywhere:** Limit iridescent or gradient borders to at most one hero focal CTA.
16. **No Inconsistent Border Radii:** Lock a coherent radius scale (either sharp architectural `0px–4px` or tactile `24px–48px`), never mixing arbitrary `6px`, `14px`, and `28px` randomly.

---

## Category II: Typography & Hierarchy Slop (Rules 17–32)
17. **No Default `Inter` / `Roboto` / `Poppins` / `Open Sans` / `Space Grotesk`:** Select intentional editorial, grotesque, or technical pairings.
18. **No Flat Type Scales:** Maintain >= 1.25x ratio between adjacent heading tiers on marketing surfaces (`3x–5x` jump between eyebrow/subhead and hero drama display).
19. **No Uncapped Line Lengths:** Constrain paragraphs to `58ch–68ch` (`max-width: 68ch`).
20. **No Loose Display Tracking:** Tighten display headings (`-0.025em` to `-0.04em`) and display leading (`0.95–1.12`).
21. **No Cramped Body Leading:** Keep body text line-height between `1.5` and `1.65`.
22. **No Proportional Numbers in Data/Pricing:** Enforce `font-variant-numeric: tabular-nums` on all metrics, timers, prices, and tables.
23. **No Widows & Orphans:** Apply `text-wrap: balance` on headings and `text-wrap: pretty` on paragraphs.
24. **No Uppercase Tracked Eyebrow Clichés Above Every Heading:** Use numbered indices (`01`), `//` technical prefixes, or clean typographic hierarchy instead of repetitive `11px` uppercase pills.
25. **No Center-Aligned Multi-Line Paragraphs:** Left-align body copy (`> 2 lines`) for clean eye-tracking anchors.
26. **No Fake Font Weights:** Load actual variable or discrete weights (`400, 500, 600, 700` + `Italic`) rather than letting browsers synthesize faux bold/italic.
27. **No Mixing 4+ Font Families:** Cap at 2 families (or 3 when pairing Display Sans + Drama Serif + Data Mono).
28. **No Undersized Micro-Text:** Keep UI labels >= 12px (`0.75rem`) and body copy >= 16px (`1rem`).
29. **No Unstyled `<code>` or Monospace Blocks:** Match monospace `x-height` (`0.92em`) when inline with sans-serif prose.
30. **No Orphaned Punctuation in Display Headlines:** Deliberately break lines at semantic phrases.
31. **No Giant Empty Hero Subheads:** Pair massive display headlines with tight, high-signal 1–2 sentence propositions.
32. **No Inconsistent Numeral Formats:** Standardize currency, percentages, and units across the entire page.

---

## Category III: Layout & Spatial Slop (Rules 33–50)
33. **No 3-Column Icon-Tile Feature Grids:** Ban the row of 3 identical rounded cards each containing a tinted square icon, bold title, and 2 lines of filler text.
34. **No Bento Grid Spam:** Do not force unrelated content into trendy asymmetrical rounded boxes with arbitrary spans.
35. **No Nested Cards Inside Cards:** Never place a bordered/shadowed card inside another bordered/shadowed card.
36. **No Thick `border-left` Accent Stripes:** Ban `border-left: 4px solid var(--accent)` on callouts, testimonials, or stat blocks.
37. **No Symmetrical Center-Everything Layouts:** Alternate asymmetric splits, sticky left rails, and offset editorial overlaps.
38. **No Claustrophobic Sections:** Maintain `96px–160px` vertical section padding on desktop and `30–40%` open negative space.
39. **No Uniform Box Padding Everywhere:** Group tightly related label+value pairs (`4px–8px`) and separate distinct groups generously (`32px–64px`).
40. **No Fake Browser Mockup Screenshots Without Purpose:** Build live interactive DOM artifacts instead of static `<img>` mockups with red/yellow/green traffic-light dots.
41. **No Carousel Sliders for Primary Content:** Avoid hiding critical features behind tiny pagination dots.
42. **No Logo-Cloud Clutter:** If displaying partners/press, render monochrome SVG wordmarks at uniform optical height (`20px–24px`) and low opacity (`0.55`).
43. **No Bloated 5-Column Mega-Footers on Focused Landing Pages:** Keep footers architectural—brand signature, 2–3 concise link columns, and a live operational status indicator.
44. **No Horizontal Overflow on Mobile:** Guarantee zero `overflow-x` bleed at `390px` viewport width.
45. **No Cramped Mobile Touch Targets:** Ensure every button, link, and toggle meets >= 44x44px hit area.
46. **No Sticky Header Overlap Bugs:** Offset anchor scroll targets with `scroll-margin-top: 6rem`.
47. **No Orphaned Single Cards on Tablet Breakpoints:** Use `grid-cols-1 md:grid-cols-2 lg:grid-cols-3` or deliberate 2-up editorial splits.
48. **No Generic Hero Right-Side Floating Dashboard Mockup:** Use full-bleed cinema, 50/50 procedural canvas, or sculptural editorial framing.
49. **No Unaligned Baseline Grids:** Align horizontal neighbors on shared typographic or grid baselines.
50. **No Decorative Floating Blobs/Waves:** Eliminate random CSS `border-radius: 43% 57% 70% 30%` organic blobs floating behind text.

---

## Category IV: Copywriting & Content Slop (Rules 51–66)
51. **Ban LLM Hype Verbs:** Never write *"Supercharge"*, *"Unleash"*, *"Elevate"*, *"Revolutionize"*, *"Transform"*, or *"Empower"*.
52. **Ban LLM Adjectives:** Never write *"Seamless"*, *"Cutting-edge"*, *"Next-gen"*, *"Game-changing"*, *"All-in-one"*, or *"Effortless"*.
53. **Ban LLM Filler Verbs:** Never write *"Delve"*, *"Harness"*, *"Navigate"*, *"Foster"*, or *"Streamline"*.
54. **Ban Contrarian Triplets:** Never use *"Not X. Not Y. Just Z."* or *"Less noise. More signal."*
55. **Ban *"Crafted for modern teams"* / *"Built for scale"*:** State the exact technical or operational mechanism instead.
56. **No Generic CTAs:** Replace *"Get Started"*, *"Learn More"*, and *"Submit"* with concrete outcomes (*"Deploy cluster"*, *"Book architecture review"*, *"Inspect live telemetry"*).
57. **No *"John Doe"* / *"Jane Smith"* / *"Acme Corp"*:** Use realistic, culturally varied names and authentic company entities.
58. **No Round Fake Vanity Metrics:** Replace *"99.99% uptime"* and *"10,000+ users"* with specific, believable operational metrics (*"14.2ms p99 latency"*, *"1,420 active nodes"*).
59. **No *"Lorem ipsum"* or *"TBD"*:** Write complete, domain-accurate copy for every slot.
60. **No Emoji Bullet Lists:** Never use rocket, sparkles, fire, or checkmark emojis as UI list markers.
61. **No Exclamation-Mark Inflation:** Cap exclamation points at zero for editorial/luxury/technical brands.
62. **No Vague Testimonial Platitudes:** Every quote must cite a concrete before/after operational result, role, and organization.
63. **No Redundant Subheadlines:** Never repeat the headline's exact words in the paragraph directly beneath it.
64. **No Passive-Voice Feature Descriptions:** Lead with active, concrete system behavior.
65. **No Fake Discount Countdowns:** Never add manipulative urgency timers on high-craft brands.
66. **No Unexplained Acronyms:** Pair domain acronyms with crisp context on first appearance.

---

## Category V: Motion, Icons & Code Slop (Rules 67–80)
67. **No `transition: all`:** Explicitly transition only `transform`, `opacity`, `background-color`, `border-color`, or `clip-path`.
68. **No Layout-Thrashing Animations:** Never animate `width`, `height`, `top`, `left`, `margin`, or `padding`.
69. **No Default `ease` or `bounce` Curves:** Use weighted exponential/cubic deceleration (`power3.out`, `power4.out`, `cubic-bezier(0.16, 1, 0.3, 1)`).
70. **No Uncleaned GSAP Timelines:** Always bind animations to `gsap.context()` and call `ctx.revert()` on unmount.
71. **No Missing `prefers-reduced-motion` Support:** Collapse transforms and disable auto-playing scroll scrubs when reduced motion is requested.
72. **No Mixed Icon Libraries:** Use a single icon family (Phosphor or Lucide) with uniform stroke weight (`1.5px`) and optical sizing (`16px`, `20px`, `24px`).
73. **No Emojis as UI Icons:** Always render crisp vector `<svg>` icons.
74. **No Missing Interactive States:** Every clickable element must define `hover`, `active` (`scale(0.98)`), `focus-visible`, and `disabled` styling.
75. **No Generic Pulsing Gray Skeletons:** Match loading states to exact component geometry.
76. **No Unthrottled `mousemove` DOM Queries:** Use `gsap.quickTo()` or `requestAnimationFrame` with cached bounding rects.
77. **No Uncapped Retina Canvas DPI:** Clamp `window.devicePixelRatio` to `Math.min(window.devicePixelRatio, 2)` so 4K/5K displays stay locked at 60fps.
78. **No Broken External Stock Links:** Use verified Unsplash photo IDs or self-contained procedural `<canvas>`/`<svg>` visuals.
79. **No Custom Cursors on Touch Devices:** Guard custom cursor logic behind `window.matchMedia('(pointer: fine)').matches`.
80. **No Shipping Without Visual Render Audit:** Always inspect desktop (`1440×900`) and mobile (`390×844`) renders via Obscura before finishing.
