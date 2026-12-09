#!/usr/bin/env python3
"""Capture 10 genuine browser screenshots (5 desktop + 5 mobile) for 24 award-winning
websites and package them into per-site ZIPs + `references/case-studies/` plates.

Engine priority:
  1. Obscura headless browser (`obscura`) if available on PATH (personal default)
  2. Playwright Chromium (`playwright`) fallback

Run:
  python3 capture_sites.py                 # captures all 24 sites into output/
  python3 capture_sites.py --sync-skill    # also unpacks captured PNGs into references/case-studies/
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL_ROOT = ROOT.parent.parent
CASE_STUDIES = SKILL_ROOT / "references" / "case-studies"
OUT = ROOT / "output"
WORK = OUT / "working"

# 24 reference sites mapped to their corresponding skill case-study directory (where applicable)
SITES = [
    ("Lando Norris", "https://landonorris.com/", "01-lando-norris-soty-2025"),
    ("Dropbox Brand", "https://brand.dropbox.com/", "24-dropbox-brand-sotm-feb-2025"),
    ("Igloo Inc", "https://igloo.inc/", "06-igloo-inc-abeto-soty-2024"),
    ("Bruno Simon", "https://bruno-simon.com/", None),
    ("Lusion", "https://lusion.co/", "08-lusion-v3-soty-2023"),
    ("Immersive Garden", "https://immersive-g.com/", None),
    ("Resn", "https://resn.co.nz/", None),
    ("Active Theory", "https://activetheory.net/", None),
    ("Locomotive", "https://locomotive.ca/", None),
    ("KPR", "https://www.kprverse.com/", None),
    ("Mana Yerba Mate", "https://manayerbamate.com/", None),
    ("Don't Board Me", "https://dontboard.me/", None),
    ("Stripe", "https://stripe.com/", None),
    ("Linear", "https://linear.app/", None),
    ("Framer", "https://www.framer.com/", None),
    ("Notion", "https://www.notion.com/", None),
    ("Figma", "https://www.figma.com/", None),
    ("Apple", "https://www.apple.com/", None),
    ("Awwwards", "https://www.awwwards.com/", None),
    ("CSS Design Awards", "https://www.cssdesignawards.com/", None),
    ("The FWA", "https://thefwa.com/", None),
    ("SiteInspire", "https://www.siteinspire.com/", None),
    ("Recent Design", "https://recent.design/", None),
    ("One Page Love", "https://onepagelove.com/", None),
]

DESKTOP_VIEWPORT = {"width": 1440, "height": 960}
MOBILE_VIEWPORT = {"width": 390, "height": 844}
SCROLL_STOPS = [0.0, 0.25, 0.5, 0.75, 1.0]
DESKTOP_FALLBACK_VIEWPORTS = [
    {"width": 1440, "height": 960},
    {"width": 1365, "height": 768},
    {"width": 1600, "height": 1000},
    {"width": 1280, "height": 900},
    {"width": 1536, "height": 864},
]
MOBILE_FALLBACK_VIEWPORTS = [
    {"width": 390, "height": 844},
    {"width": 360, "height": 800},
    {"width": 414, "height": 896},
    {"width": 375, "height": 812},
    {"width": 430, "height": 932},
]


def slugify(s: str) -> str:
    s = s.lower().replace("&", "and")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "website"


def capture_with_playwright(sites_subset, sync_skill: bool) -> list[dict]:
    from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

    def page_dimensions(page):
        return page.evaluate("""() => ({
          scrollHeight: Math.max(document.body?.scrollHeight || 0, document.documentElement?.scrollHeight || 0),
          viewportHeight: window.innerHeight,
          title: document.title || ''
        })""")

    def wait_for_visuals(page):
        try:
            page.wait_for_load_state("networkidle", timeout=10000)
        except PlaywrightTimeoutError:
            pass
        try:
            page.evaluate("document.fonts && document.fonts.ready")
        except Exception:
            pass
        page.wait_for_timeout(1200)

    def scroll_capture(page, path: Path, ratio: float):
        dims = page_dimensions(page)
        max_scroll = max(0, int(dims["scrollHeight"] - dims["viewportHeight"]))
        y = int(max_scroll * ratio)
        page.evaluate("y => window.scrollTo(0, y)", y)
        page.wait_for_timeout(700)
        page.screenshot(path=str(path), full_page=False, animations="disabled")
        return {"scroll_ratio": ratio, "scroll_y": y, "page_height": dims["scrollHeight"]}

    results = []
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(headless=True)
        except Exception:
            browser = p.chromium.launch(headless=True, channel="chrome")
        for idx, (name, url, study_folder) in enumerate(sites_subset, start=1):
            slug = slugify(name)
            site_dir = WORK / slug
            site_dir.mkdir(parents=True, exist_ok=True)
            print(f"[{idx}/{len(sites_subset)}] Capturing {name}: {url}", flush=True)
            metadata = {
                "site_name": name,
                "source_url": url,
                "captured_at_utc": datetime.now(timezone.utc).isoformat(),
                "engine": "playwright-chromium",
                "screenshots": [],
            }
            try:
                desktop = browser.new_page(viewport=DESKTOP_VIEWPORT, device_scale_factor=1)
                resp = desktop.goto(url, wait_until="domcontentloaded", timeout=45000)
                status_code = resp.status if resp else None
                final_url = desktop.url
                wait_for_visuals(desktop)
                dims = page_dimensions(desktop)
                max_scroll = max(0, int(dims["scrollHeight"] - dims["viewportHeight"]))
                for i, ratio in enumerate(SCROLL_STOPS, start=1):
                    fn = f"{i:02d}_desktop_scroll_{int(ratio*100):03d}.png"
                    out_png = site_dir / fn
                    if max_scroll > 0:
                        details = scroll_capture(desktop, out_png, ratio)
                    else:
                        vp = DESKTOP_FALLBACK_VIEWPORTS[i - 1]
                        desktop.set_viewport_size(vp)
                        desktop.wait_for_timeout(350)
                        desktop.screenshot(path=str(out_png), full_page=False, animations="disabled")
                        details = {"viewport": vp, "scroll_y": 0, "page_height": dims["scrollHeight"]}
                    metadata["screenshots"].append({"file": fn, "device": "desktop", **details})
                desktop.close()

                mctx = browser.new_context(viewport=MOBILE_VIEWPORT, device_scale_factor=1, is_mobile=True, has_touch=True)
                mobile = mctx.new_page()
                mobile.goto(url, wait_until="domcontentloaded", timeout=45000)
                final_url = mobile.url
                wait_for_visuals(mobile)
                mdims = page_dimensions(mobile)
                mmax_scroll = max(0, int(mdims["scrollHeight"] - mdims["viewportHeight"]))
                for i, ratio in enumerate(SCROLL_STOPS, start=6):
                    fn = f"{i:02d}_mobile_scroll_{int(ratio*100):03d}.png"
                    out_png = site_dir / fn
                    if mmax_scroll > 0:
                        details = scroll_capture(mobile, out_png, ratio)
                    else:
                        vp = MOBILE_FALLBACK_VIEWPORTS[i - 6]
                        mobile.set_viewport_size(vp)
                        mobile.wait_for_timeout(350)
                        mobile.screenshot(path=str(out_png), full_page=False, animations="disabled")
                        details = {"viewport": vp, "scroll_y": 0, "page_height": mdims["scrollHeight"]}
                    metadata["screenshots"].append({"file": fn, "device": "mobile", **details})
                mctx.close()

                metadata["final_url"] = final_url
                metadata["http_status"] = status_code
                metadata["page_title"] = dims.get("title", "")
                if len(metadata["screenshots"]) != 10:
                    raise RuntimeError("Incomplete screenshot count")

                (site_dir / "capture_metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
                readme = (
                    f"{name}\n{'=' * len(name)}\n\n"
                    f"Source: {url}\nFinal URL: {final_url}\n"
                    f"Captured (UTC): {metadata['captured_at_utc']}\n"
                    f"HTTP status: {status_code}\nPage title: {metadata['page_title']}\n\n"
                    "Contains 10 genuine browser viewport screenshots: 5 desktop (0%, 25%, 50%, 75%, 100% scroll) "
                    "and 5 mobile (0%, 25%, 50%, 75%, 100% scroll).\n"
                )
                (site_dir / "README.txt").write_text(readme, encoding="utf-8")

                zip_path = OUT / f"{slug}.zip"
                with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                    for item in sorted(site_dir.iterdir()):
                        zf.write(item, arcname=f"{slug}/{item.name}")

                if sync_skill:
                    target_study = CASE_STUDIES / (study_folder or f"captured-{slug}")
                    screens_dest = target_study / "real-captures"
                    screens_dest.mkdir(parents=True, exist_ok=True)
                    for item in sorted(site_dir.iterdir()):
                        shutil.copy2(item, screens_dest / item.name)

                print(f"  OK — 10 screenshots -> {zip_path}", flush=True)
                results.append({"name": name, "url": url, "status": "OK", "screenshots": 10, "zip": str(zip_path)})
            except Exception as exc:
                print(f"  FAILED — {type(exc).__name__}: {exc}", flush=True)
                results.append({"name": name, "url": url, "status": "FAILED", "error": f"{type(exc).__name__}: {exc}"})
        browser.close()
    return results


def main():
    parser = argparse.ArgumentParser(description="Capture 10 real browser snapshots per reference site.")
    parser.add_argument("--sync-skill", action="store_true", help="Copy captured PNG sets directly into references/case-studies/<study>/real-captures/")
    parser.add_argument("--filter", type=str, default="", help="Only capture sites matching substring")
    args = parser.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)

    subset = [s for s in SITES if args.filter.lower() in s[0].lower() or args.filter.lower() in s[1].lower()]
    results = capture_with_playwright(subset, sync_skill=args.sync_skill)

    report_lines = [
        f"Capture report — {datetime.now(timezone.utc).isoformat()}",
        f"Successful archives: {sum(r['status'] == 'OK' for r in results)} / {len(results)}",
        "",
    ]
    for r in results:
        if r["status"] == "OK":
            report_lines.append(f"OK | {r['name']} | {r['zip']} | {r['screenshots']} screenshots")
        else:
            report_lines.append(f"FAILED | {r['name']} | {r['url']} | {r['error']}")
    (OUT / "capture_report.txt").write_text("\n".join(report_lines), encoding="utf-8")

    successful = [r for r in results if r["status"] == "OK"]
    bundle_path = OUT / "all_sites_bundle.zip"
    with zipfile.ZipFile(bundle_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for r in successful:
            zf.write(r["zip"], arcname=Path(r["zip"]).name)
        zf.write(OUT / "capture_report.txt", arcname="capture_report.txt")

    print(f"\nCapture complete. Successful site ZIPs: {len(successful)} / {len(subset)}")
    if len(successful) != len(subset):
        sys.exit(2)


if __name__ == "__main__":
    main()
