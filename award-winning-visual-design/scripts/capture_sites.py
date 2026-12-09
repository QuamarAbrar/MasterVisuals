#!/usr/bin/env python3
"""Capture ten real viewport screenshots for each site in the MasterVisuals registry.

The default pack is five desktop + five mobile screenshots, paired by approximate
page region. The script captures visual evidence and browser-observable metadata;
it does not claim that screenshots are completed UX analysis.

Install:
  python -m pip install -r requirements.txt
  python -m playwright install chromium

Run:
  python scripts/capture_sites.py
  python scripts/capture_sites.py --site lando-norris
  python scripts/capture_sites.py --list-sites
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY = ROOT / "references" / "website-registry.json"
DEFAULT_OUTPUT = ROOT / "output"
DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}
SCROLL_TARGETS = [0.0, 0.25, 0.50, 0.75, 1.0]
DESKTOP_FALLBACK = [
    {"width": 1440, "height": 900}, {"width": 1365, "height": 768},
    {"width": 1600, "height": 1000}, {"width": 1280, "height": 900},
    {"width": 1536, "height": 864},
]
MOBILE_FALLBACK = [
    {"width": 390, "height": 844}, {"width": 360, "height": 800},
    {"width": 414, "height": 896}, {"width": 375, "height": 812},
    {"width": 430, "height": 932},
]


def slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-") or "site"


def clean_cell(value: Any) -> str:
    """Make values safe for one Markdown table cell."""
    return re.sub(r"\s+", " ", str(value or "")).strip().replace("|", " / ")


def page_facts(page) -> dict[str, Any]:
    return page.evaluate("""() => {
      const visible = (el) => {
        const r = el.getBoundingClientRect();
        const s = getComputedStyle(el);
        return s.display !== 'none' && s.visibility !== 'hidden' &&
          Number(s.opacity) > 0 && r.width > 0 && r.height > 0;
      };
      const clean = (s) => (s || '').replace(/\\s+/g, ' ').trim().slice(0, 180);
      const headings = [...document.querySelectorAll('h1,h2,h3')]
        .filter(visible).map(el => {
          const r = el.getBoundingClientRect();
          return {tag: el.tagName.toLowerCase(), text: clean(el.innerText || el.textContent),
            document_y: Math.round(r.top + window.scrollY), x: Math.round(r.left),
            width: Math.round(r.width)};
        }).filter(x => x.text);
      const sections = [...document.querySelectorAll('main section, main article, [role=main] section, section')]
        .filter(visible).map(el => {
          const r = el.getBoundingClientRect();
          const h = el.querySelector('h1,h2,h3');
          return {label: clean(h?.innerText || h?.textContent || el.getAttribute('aria-label') || el.id || ''),
            document_y: Math.round(r.top + window.scrollY), height: Math.round(r.height)};
        }).filter(x => x.height > 0);
      const controls = [...document.querySelectorAll('a,button,input,select,textarea,[role=button],[role=link],[role=tab]')]
        .filter(visible).slice(0, 160).map(el => ({
          tag: el.tagName.toLowerCase(), role: el.getAttribute('role') || '',
          label: clean(el.getAttribute('aria-label') || el.innerText || el.value || el.title || el.textContent),
          href: el.tagName === 'A' ? el.href : '', type: el.getAttribute('type') || ''
        })).filter(x => x.label || x.href);
      const scrollHeight = Math.max(document.body?.scrollHeight || 0, document.documentElement?.scrollHeight || 0);
      return {title: document.title || '', scroll_height: scrollHeight,
        viewport_height: window.innerHeight, headings, sections, controls};
    }""")


def visible_snapshot_facts(page) -> dict[str, Any]:
    return page.evaluate("""() => {
      const clean = (s) => (s || '').replace(/\\s+/g, ' ').trim().slice(0, 140);
      const inView = (el) => {
        const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
        return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < window.innerHeight &&
          s.display !== 'none' && s.visibility !== 'hidden' && Number(s.opacity) > 0;
      };
      const headings = [...document.querySelectorAll('h1,h2,h3')].filter(inView)
        .map(el => clean(el.innerText || el.textContent)).filter(Boolean).slice(0, 12);
      const controls = [...document.querySelectorAll('a,button,input,select,textarea,[role=button],[role=link],[role=tab]')]
        .filter(inView).slice(0, 35).map(el => clean(el.getAttribute('aria-label') || el.innerText || el.value || el.title || el.textContent)).filter(Boolean);
      const dialogs = [...document.querySelectorAll('[role=dialog],[aria-modal=true]')].filter(inView)
        .map(el => clean(el.innerText || el.getAttribute('aria-label'))).filter(Boolean).slice(0, 5);
      return {visible_headings: headings, visible_controls: controls, visible_dialogs: dialogs};
    }""")


def wait_for_page(page, settle_ms: int) -> None:
    try:
        page.wait_for_load_state("networkidle", timeout=12000)
    except Exception:
        # Some marketing sites keep analytics/media connections open indefinitely.
        pass
    try:
        page.evaluate("() => document.fonts ? document.fonts.ready : Promise.resolve()")
    except Exception:
        pass
    page.wait_for_timeout(settle_ms)


def warm_lazy_content(page, settle_ms: int) -> None:
    """Visit the document in controlled steps to trigger lazy images/sections."""
    try:
        metrics = page.evaluate("""() => ({height: Math.max(document.body?.scrollHeight || 0,
          document.documentElement?.scrollHeight || 0), viewport: window.innerHeight})""")
        height = int(metrics.get("height", 0))
        step = max(320, int(metrics.get("viewport", 800) * 0.72))
        for y in range(0, height, step):
            page.evaluate("y => window.scrollTo(0, y)", y)
            page.wait_for_timeout(min(220, max(80, settle_ms // 5)))
        page.evaluate("() => window.scrollTo(0, 0)")
        page.wait_for_timeout(settle_ms)
    except Exception:
        # Keep capture possible on pages that disable programmatic scrolling.
        try:
            page.evaluate("() => window.scrollTo(0, 0)")
        except Exception:
            pass


def choose_scroll_position(facts: dict[str, Any], ratio: float,
                           used_positions: list[int] | None = None) -> tuple[int, str, str]:
    max_scroll = max(0, int(facts["scroll_height"] - facts["viewport_height"]))
    target = int(max_scroll * ratio)
    used_positions = used_positions or []
    if ratio == 0.0:
        return 0, "opening / hero", "scroll_ratio"
    if ratio == 1.0:
        return max_scroll, "page end / footer", "scroll_ratio"

    candidates = (facts.get("headings") or []) + (facts.get("sections") or [])
    min_delta = max(180, int(facts["viewport_height"] * 0.28))
    distinct = [item for item in candidates if all(
        abs(int(item.get("document_y", 0)) - y) >= min_delta for y in used_positions
    )]
    pool = distinct or candidates
    if pool:
        best = min(pool, key=lambda item: abs(int(item.get("document_y", target)) - target))
        y = max(0, min(max_scroll, int(best.get("document_y", target)) - 80))
        label = best.get("text") or best.get("label") or f"scroll {int(ratio * 100)}%"
        method = "heading_landmark" if "text" in best else "section_landmark"
        return y, clean_cell(label)[:140], method
    return target, f"scroll {int(ratio * 100)}%", "scroll_ratio"


def write_analysis_template(site: dict[str, Any], meta: dict[str, Any], folder: Path) -> None:
    rows = []
    for shot in meta["screenshots"]:
        rows.append(
            f"### {shot['id']} — `{shot['file']}`\n\n"
            f"- **Viewport / device:** {shot['device']} {shot['viewport']['width']}×{shot['viewport']['height']}\n"
            f"- **Page region / state:** {shot.get('section_label','')}\n"
            f"- **Capture position:** scrollY={shot['scroll_y']}; {shot['capture_method']}\n"
            f"- **Visible headings:** {', '.join(shot.get('visible_headings', [])) or 'none detected'}\n"
            f"- **Visible controls (DOM inventory):** {', '.join(shot.get('visible_controls', [])[:10]) or 'none detected'}\n"
            f"- **Duplicate of:** {shot.get('duplicate_of') or 'none detected'}\n"
            "- **Composition / hierarchy:** PENDING — first fixation, alignment, scale, whitespace, crop, sticky layers.\n"
            "- **Information architecture / navigation:** PENDING — visible sequence, orientation, local/global navigation.\n"
            "- **Typography / content rhythm:** PENDING — visible type hierarchy, line length, wrapping, copy density.\n"
            "- **Color / imagery / surfaces:** PENDING — roles, contrast signals, crop, material, border/shadow treatment.\n"
            "- **Controls / affordance:** PENDING — describe visible cues; state explicitly whether behavior was tested.\n"
            "- **Accessibility signals:** PENDING — describe visible evidence only; no compliance claim from a screenshot.\n"
            "- **Observed:** PENDING — pixels only; separate observation from inference.\n"
            "- **UX significance:** PENDING — interpret cautiously; do not claim causality.\n"
            "- **Implementation implication:** PENDING — conditional, responsive and accessible rule.\n"
            f"- **Responsive pair / comparison:** {shot.get('responsive_pair_id','')} — compare with {shot.get('paired_with','')} and record actual differences.\n"
            "- **Finding IDs:** PENDING — list Fxx IDs or `NO_SEPARATE_FINDING: reason`.\n"
            "- **Confidence / verification:** PENDING\n"
        )
    lenses = "\n".join(f"- {item}" for item in site.get("inspection_lens", [])) or "- Define a site-specific inspection lens."
    destinations = "\n".join(f"- `{p}`" for p in site.get("candidate_skill_destinations", [])) or "- Choose an exact path under `references/`."
    content = f"""# {site['name']} — Evidence-Mapped UX / Visual Systems Case Study

> **Evidence status:** PENDING  
> **Category:** {site.get('category','not specified')}  
> **Canonical URL:** {site['url']}  
> **Final URL:** {meta.get('final_url','')}  
> **Captured (UTC):** {meta['captured_at_utc']}  
> **Browser:** {meta.get('browser','')}  
> **Page title:** {meta.get('page_title','')}  
> **Snapshot count:** {len(meta['screenshots'])}  
> **Award provenance:** not verified by the capture process.  
> **Site guide:** {site.get('guide','')}

## Site-specific inspection lens

These questions are prompts, not findings:
{lenses}

## Candidate skill destinations

These are routing suggestions only. Choose the exact destination after inspecting evidence:
{destinations}

## Screenshot-by-screenshot map

Inspect every PNG. Replace every PENDING field, preserve IDs and filenames, and cite the corresponding finding IDs.

{chr(10).join(rows)}
## Evidence-linked findings and skill mapping

For every reusable pattern, create one `Fxx` record. Every record must cite exact evidence IDs and map an exact skill rule.

### F01 — [short, falsifiable finding title]

- **Observed:** PENDING
- **Interpretation:** PENDING
- **Implementation rule:** PENDING
- **Do not reuse when:** PENDING
- **Evidence IDs:** PENDING — e.g. `S01, S06`
- **Skill destination:** PENDING — exact path under `references/`.
- **Skill rule to add / amend / reject:** PENDING — specific, actionable rule.
- **Confidence:** low | medium | high
- **Verification:** screenshot | live interaction | DOM inspection | source inspection | inferred

## UX system synthesis

### Information architecture and navigation
PENDING

### Visual hierarchy, layout grammar, and content rhythm
PENDING

### Typography, color, imagery, and surfaces
PENDING

### Interaction and state model
PENDING — distinguish visible affordances from tested behavior.

### Motion and scroll choreography
PENDING — static screenshots do not establish timing or easing.

### Responsive behavior
PENDING

### Accessibility and resilience
PENDING — list actual tests and untested areas separately.

### Conversion, trust, and content strategy
PENDING

## Translation into MasterVisuals

| Pattern ID | Reusable principle | Skill destination | Constraints / failure mode | Evidence IDs | Confidence |
|---|---|---|---|---|---|
| P01 | PENDING | PENDING | PENDING | S01 | low |

## Known gaps and verification

- **Screenshots visually inspected:** PENDING / {len(meta['screenshots'])}
- **Interactions tested:** PENDING
- **Motion tested:** PENDING
- **Accessibility tested:** PENDING
- **Skill references updated:** PENDING
- **Audit command/result:** not run
"""
    (folder / "ANALYSIS.md").write_text(content, encoding="utf-8")


def write_snapshot_map(meta: dict[str, Any], folder: Path) -> None:
    lines = [
        f"# Snapshot map — {meta['site_name']}", "",
        "Metadata below is machine-collected. Complete Observation and Finding IDs only after visual inspection.", "",
        "| ID | File | Device / viewport | Region / capture method | Visible headings | Duplicate of | Observation | Finding IDs / reason |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for s in meta["screenshots"]:
        heads = clean_cell("; ".join(s.get("visible_headings", []))) or "—"
        region = clean_cell(f"{s.get('section_label','')} / {s.get('capture_method','')} / {s.get('responsive_pair_id','')} / y={s.get('scroll_y',0)}")
        lines.append(
            f"| {s['id']} | `{s['file']}` | {s['device']} {s['viewport']['width']}×{s['viewport']['height']} | "
            f"{region} | {heads} | {s.get('duplicate_of') or '—'} | PENDING | PENDING |"
        )
    (folder / "SNAPSHOT_MAP.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def capture_device(browser, site: dict[str, Any], device: str,
                   base_viewport: dict[str, int], fallbacks: list[dict[str, int]],
                   start_index: int, folder: Path, timeout_ms: int,
                   settle_ms: int) -> tuple[list[dict[str, Any]], str | None, int | None, str]:
    context = browser.new_context(
        viewport=base_viewport,
        device_scale_factor=1,
        is_mobile=(device == "mobile"),
        has_touch=(device == "mobile"),
    )
    page = context.new_page()
    response_status = None
    final_url = site["url"]
    shots: list[dict[str, Any]] = []
    page_title = ""
    try:
        response = page.goto(site["url"], wait_until="domcontentloaded", timeout=timeout_ms)
        response_status = response.status if response else None
        if response_status is None or response_status >= 400:
            raise RuntimeError(f"Main document returned HTTP {response_status}")
        final_url = page.url
        wait_for_page(page, settle_ms)
        warm_lazy_content(page, settle_ms)
        facts = page_facts(page)
        page_title = facts.get("title", "")
        if not page_title and facts.get("scroll_height", 0) <= 0:
            raise RuntimeError("Page has no document title or measurable content")
        scrollable = facts["scroll_height"] > facts["viewport_height"] + 80
        used_scroll_positions: list[int] = []

        for offset, ratio in enumerate(SCROLL_TARGETS):
            shot_id = f"S{start_index + offset:02d}"
            if scrollable:
                y, label, method = choose_scroll_position(facts, ratio, used_scroll_positions)
                min_delta = max(180, int(base_viewport["height"] * 0.28))
                if ratio not in (0.0, 1.0) and any(abs(y - prior) < min_delta for prior in used_scroll_positions):
                    max_scroll = max(0, facts["scroll_height"] - facts["viewport_height"])
                    y = int(max(0, min(max_scroll, max_scroll * ratio)))
                    label, method = f"scroll {int(ratio * 100)}% (distinct fallback)", "scroll_ratio"
                used_scroll_positions.append(y)
                page.evaluate("y => window.scrollTo(0, y)", y)
                page.wait_for_timeout(settle_ms)
                viewport = dict(base_viewport)
            else:
                viewport = fallbacks[offset]
                page.set_viewport_size(viewport)
                page.wait_for_timeout(settle_ms)
                y, label, method = 0, f"short-page viewport variant {offset + 1}/5", "viewport_variant"
            state = visible_snapshot_facts(page)
            filename = f"{shot_id}-{device}-{slugify(label)[:38]}.png"
            path = folder / "screenshots" / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            # Disable running animations for repeatable still captures. Motion must be
            # tested separately with an interaction recording or an explicit motion test.
            page.screenshot(path=str(path), full_page=False, animations="disabled", timeout=30000)
            image_bytes = path.read_bytes()
            if not image_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
                raise RuntimeError(f"Playwright output was not a valid PNG for {shot_id}")
            digest = hashlib.sha256(image_bytes).hexdigest()
            earlier = next((item for item in shots if item.get("sha256") == digest), None)
            shots.append({
                "id": shot_id,
                "responsive_pair_id": f"P{offset + 1:02d}",
                "paired_with": f"S{(start_index + 5 + offset) if device == 'desktop' else (start_index - 5 + offset):02d}",
                "sha256": digest,
                "size_bytes": len(image_bytes),
                "duplicate_of": earlier["id"] if earlier else None,
                "file": f"screenshots/{filename}",
                "device": device,
                "viewport": viewport,
                "scroll_y": y,
                "requested_scroll_ratio": ratio,
                "section_label": label,
                "capture_method": method,
                "visible_headings": state["visible_headings"],
                "visible_controls": state["visible_controls"],
                "visible_dialogs": state["visible_dialogs"],
            })
    finally:
        context.close()
    return shots, final_url, response_status, page_title


def make_site_zip(folder: Path, zip_path: Path) -> None:
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for item in sorted(folder.rglob("*")):
            if not item.is_file() or "__pycache__" in item.parts or item.suffix == ".pyc":
                continue
            archive.write(item, arcname=f"{folder.name}/{item.relative_to(folder)}")


def capture_site(browser, site: dict[str, Any], output_dir: Path,
                 timeout_ms: int, settle_ms: int) -> dict[str, Any]:
    slug = site.get("slug") or slugify(site["name"])
    work_root = output_dir / "working" / slug
    if work_root.exists():
        shutil.rmtree(work_root)
    work_root.mkdir(parents=True, exist_ok=True)
    started = datetime.now(timezone.utc).isoformat()
    try:
        desktop_shots, final_url, status, desktop_title = capture_device(
            browser, site, "desktop", DESKTOP, DESKTOP_FALLBACK, 1,
            work_root, timeout_ms, settle_ms,
        )
        mobile_shots, mobile_final, mobile_status, mobile_title = capture_device(
            browser, site, "mobile", MOBILE, MOBILE_FALLBACK, 6,
            work_root, timeout_ms, settle_ms,
        )
        screenshots = desktop_shots + mobile_shots
        first_seen_by_hash: dict[str, str] = {}
        for shot in screenshots:
            digest = shot["sha256"]
            if digest in first_seen_by_hash:
                shot["duplicate_of"] = first_seen_by_hash[digest]
            else:
                first_seen_by_hash[digest] = shot["id"]
        metadata = {
            "schema_version": "1.2.0",
            "site_name": site["name"],
            "site_slug": slug,
            "category": site.get("category", "unspecified"),
            "source_url": site["url"],
            "final_url": mobile_final or final_url,
            "final_url_desktop": final_url,
            "final_url_mobile": mobile_final,
            "captured_at_utc": started,
            "capture_script": "MasterVisuals evidence-led capture_sites.py",
            "browser": f"Playwright Chromium {browser.version}",
            "capture_settings": {
                "desktop_viewport": DESKTOP,
                "mobile_viewport": MOBILE,
                "settle_ms": settle_ms,
                "navigation_timeout_ms": timeout_ms,
                "screenshot_animation_policy": "disabled_for_repeatable_stills",
                "lazy_content_warmup": True,
            },
            "http_status_desktop": status,
            "http_status_mobile": mobile_status,
            "page_title": desktop_title or mobile_title or "",
            "inspection_lens": site.get("inspection_lens", []),
            "candidate_skill_destinations": site.get("candidate_skill_destinations", []),
            "site_guide": site.get("guide", ""),
            "screenshots": screenshots,
            "interaction_evidence": [],
            "capture_status": "CAPTURED_NOT_ANALYZED",
        }
        if len(screenshots) != 10:
            raise RuntimeError(f"Expected 10 screenshots; created {len(screenshots)}")
        if sum(s["device"] == "desktop" for s in screenshots) != 5 or sum(s["device"] == "mobile" for s in screenshots) != 5:
            raise RuntimeError("Expected exactly five desktop and five mobile screenshots")
        if any(not (work_root / s["file"]).is_file() for s in screenshots):
            raise RuntimeError("One or more screenshot files are missing")
        (work_root / "capture_metadata.json").write_text(
            json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        write_snapshot_map(metadata, work_root)
        write_analysis_template(site, metadata, work_root)
        readme = (
            f"{site['name']}\n{'=' * len(site['name'])}\n\n"
            f"Source: {site['url']}\nFinal URL: {metadata['final_url']}\n"
            f"Captured (UTC): {started}\n\n"
            "Contains ten real viewport screenshots: five desktop and five mobile. "
            "See capture_metadata.json for exact viewport, scroll, duplicate, hash, and DOM-visible metadata. "
            "This is source evidence, not a completed UX analysis.\n"
        )
        (work_root / "README.txt").write_text(readme, encoding="utf-8")
        zip_path = output_dir / f"{slug}.zip"
        make_site_zip(work_root, zip_path)
        return {
            "name": site["name"], "url": site["url"], "status": "OK",
            "screenshot_count": 10,
            "unique_screenshot_count": len({s["sha256"] for s in screenshots}),
            "duplicate_count": sum(1 for s in screenshots if s.get("duplicate_of")),
            "zip": zip_path.name, "http_status_desktop": status,
            "http_status_mobile": mobile_status,
        }
    except Exception as exc:
        return {"name": site["name"], "url": site["url"], "status": "FAILED",
                "error": f"{type(exc).__name__}: {exc}"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--site", help="Capture only one site by exact name or slug")
    parser.add_argument("--timeout-ms", type=int, default=50000,
                        help="Navigation timeout for each desktop/mobile load (default: 50000)")
    parser.add_argument("--settle-ms", type=int, default=700,
                        help="Pause after load/scroll to stabilize visual state (default: 700)")
    parser.add_argument("--headed", action="store_true", help="Show the Chromium window while capturing")
    parser.add_argument("--list-sites", action="store_true", help="List registry entries without launching a browser")
    args = parser.parse_args()

    if args.timeout_ms < 1000 or args.settle_ms < 0:
        parser.error("--timeout-ms must be >= 1000 and --settle-ms must be >= 0")
    if not args.registry.is_file():
        raise SystemExit(f"Registry not found: {args.registry}")
    registry = json.loads(args.registry.read_text(encoding="utf-8"))
    sites = registry.get("sites", [])
    if args.site:
        sites = [s for s in sites if args.site.lower() in {s["name"].lower(), s["slug"].lower()}]
        if not sites:
            raise SystemExit(f"No exact site name or slug {args.site!r} in {args.registry}")
    if args.list_sites:
        for item in sites:
            print(f"{item['slug']}\t{item['name']}\t{item['url']}")
        return 0

    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise SystemExit(
            "Playwright is not installed. Run: python -m pip install -r requirements.txt "
            "then: python -m playwright install chromium"
        ) from exc

    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    (out / "working").mkdir(exist_ok=True)
    results = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=not args.headed)
        try:
            for index, site in enumerate(sites, start=1):
                print(f"[{index}/{len(sites)}] Capturing {site['name']} — {site['url']}", flush=True)
                result = capture_site(browser, site, out, args.timeout_ms, args.settle_ms)
                results.append(result)
                if result["status"] == "OK":
                    print(
                        f"  OK — 10 PNGs; {result['unique_screenshot_count']} unique; "
                        f"{result['duplicate_count']} exact duplicates → {result['zip']}", flush=True,
                    )
                else:
                    print(f"  FAILED — {result['error']}", flush=True)
        finally:
            browser.close()

    successful = sum(r["status"] == "OK" for r in results)
    report = [
        "# Capture report", "",
        f"Captured at: {datetime.now(timezone.utc).isoformat()}",
        f"Successful: {successful} / {len(results)}", "",
        "| Site | Status | Snapshots | Unique | Duplicates | Archive / reason |",
        "|---|---|---:|---:|---:|---|",
    ]
    for item in results:
        detail = item.get("zip", item.get("error", "")).replace("|", "/")
        report.append(
            f"| {clean_cell(item['name'])} | {item['status']} | {item.get('screenshot_count', 0)} | "
            f"{item.get('unique_screenshot_count', 0)} | {item.get('duplicate_count', 0)} | {clean_cell(detail)} |"
        )
    (out / "capture_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")

    bundle = out / "all_sites_bundle.zip"
    with zipfile.ZipFile(bundle, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for item in results:
            if item["status"] == "OK":
                site_zip = out / item["zip"]
                archive.write(site_zip, arcname=site_zip.name)
        archive.write(out / "capture_report.md", arcname="capture_report.md")

    print(f"\nSuccessful site archives: {successful} / {len(results)}")
    print(f"Master ZIP: {bundle}")
    return 0 if successful == len(results) else 2


if __name__ == "__main__":
    sys.exit(main())
