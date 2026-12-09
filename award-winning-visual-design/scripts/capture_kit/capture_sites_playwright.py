#!/usr/bin/env python3
"""Capture 10 genuine browser screenshots for each website and ZIP them individually.

Run:
  python -m pip install -r requirements.txt
  python -m playwright install chromium
  python capture_sites.py

Output:
  output/<site-slug>.zip          one archive per website (10 PNG snapshots + metadata)
  output/all_sites_bundle.zip     all successful per-site archives
  output/capture_report.txt        success/failure report

The script does not fabricate screenshots. A site's ZIP is created only after all
10 screenshots have been captured successfully.
"""
from __future__ import annotations

import csv
import json
import re
import sys
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
WORK = OUT / "working"

SITES = [
    ("Lando Norris", "https://landonorris.com/"),
    ("Dropbox Brand", "https://brand.dropbox.com/"),
    ("Igloo Inc", "https://igloo.inc/"),
    ("Bruno Simon", "https://bruno-simon.com/"),
    ("Lusion", "https://lusion.co/"),
    ("Immersive Garden", "https://immersive-g.com/"),
    ("Resn", "https://resn.co.nz/"),
    ("Active Theory", "https://activetheory.net/"),
    ("Locomotive", "https://locomotive.ca/"),
    ("KPR", "https://www.kprverse.com/"),
    ("Mana Yerba Mate", "https://manayerbamate.com/"),
    ("Don't Board Me", "https://dontboard.me/"),
    ("Stripe", "https://stripe.com/"),
    ("Linear", "https://linear.app/"),
    ("Framer", "https://www.framer.com/"),
    ("Notion", "https://www.notion.com/"),
    ("Figma", "https://www.figma.com/"),
    ("Apple", "https://www.apple.com/"),
    ("Awwwards", "https://www.awwwards.com/"),
    ("CSS Design Awards", "https://www.cssdesignawards.com/"),
    ("The FWA", "https://thefwa.com/"),
    ("SiteInspire", "https://www.siteinspire.com/"),
    ("Recent Design", "https://recent.design/"),
    ("One Page Love", "https://onepagelove.com/"),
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


def capture_site(browser, name: str, url: str):
    slug = slugify(name)
    site_dir = WORK / slug
    site_dir.mkdir(parents=True, exist_ok=True)
    metadata = {
        "site_name": name,
        "source_url": url,
        "captured_at_utc": datetime.now(timezone.utc).isoformat(),
        "screenshots": [],
    }

    response_status = None
    final_url = url
    try:
        # Desktop captures
        desktop = browser.new_page(viewport=DESKTOP_VIEWPORT, device_scale_factor=1)
        response = desktop.goto(url, wait_until="domcontentloaded", timeout=45000)
        response_status = response.status if response else None
        final_url = desktop.url
        wait_for_visuals(desktop)
        dims = page_dimensions(desktop)
        max_scroll = max(0, int(dims["scrollHeight"] - dims["viewportHeight"]))
        for i, ratio in enumerate(SCROLL_STOPS, start=1):
            filename = f"{i:02d}_desktop_scroll_{int(ratio*100):03d}.png"
            path = site_dir / filename
            if max_scroll > 0:
                details = scroll_capture(desktop, path, ratio)
            else:
                # Short/one-screen pages: make five genuine captures at distinct desktop sizes.
                vp = DESKTOP_FALLBACK_VIEWPORTS[i - 1]
                desktop.set_viewport_size(vp)
                desktop.wait_for_timeout(350)
                desktop.screenshot(path=str(path), full_page=False, animations="disabled")
                details = {"viewport": vp, "scroll_y": 0, "page_height": dims["scrollHeight"]}
            metadata["screenshots"].append({"file": filename, "device": "desktop", **details})
        desktop.close()

        # Mobile captures
        mobile_context = browser.new_context(
            viewport=MOBILE_VIEWPORT,
            device_scale_factor=1,
            is_mobile=True,
            has_touch=True,
        )
        mobile = mobile_context.new_page()
        mobile.goto(url, wait_until="domcontentloaded", timeout=45000)
        final_url = mobile.url
        wait_for_visuals(mobile)
        mdims = page_dimensions(mobile)
        mmax_scroll = max(0, int(mdims["scrollHeight"] - mdims["viewportHeight"]))
        for i, ratio in enumerate(SCROLL_STOPS, start=6):
            filename = f"{i:02d}_mobile_scroll_{int(ratio*100):03d}.png"
            path = site_dir / filename
            if mmax_scroll > 0:
                details = scroll_capture(mobile, path, ratio)
            else:
                vp = MOBILE_FALLBACK_VIEWPORTS[i - 6]
                mobile.set_viewport_size(vp)
                mobile.wait_for_timeout(350)
                mobile.screenshot(path=str(path), full_page=False, animations="disabled")
                details = {"viewport": vp, "scroll_y": 0, "page_height": mdims["scrollHeight"]}
            metadata["screenshots"].append({"file": filename, "device": "mobile", **details})
        mobile_context.close()

        metadata["final_url"] = final_url
        metadata["http_status"] = response_status
        metadata["page_title"] = dims.get("title", "")
        if len(metadata["screenshots"]) != 10 or not all((site_dir / x["file"]).is_file() for x in metadata["screenshots"]):
            raise RuntimeError("Did not produce all 10 screenshot files")

        (site_dir / "capture_metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
        readme = (
            f"{name}\n{'=' * len(name)}\n\n"
            f"Source: {url}\nFinal URL: {final_url}\n"
            f"Captured (UTC): {metadata['captured_at_utc']}\n"
            f"HTTP status: {response_status}\nPage title: {metadata['page_title']}\n\n"
            "This archive contains 10 genuine browser viewport screenshots: five desktop and five mobile. "
            "For scrollable pages, captures are positioned at 0%, 25%, 50%, 75%, and 100% of the scroll range. "
            "For short pages, distinct viewport sizes are used instead.\n"
        )
        (site_dir / "README.txt").write_text(readme, encoding="utf-8")

        zip_path = OUT / f"{slug}.zip"
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for item in sorted(site_dir.iterdir()):
                zf.write(item, arcname=f"{slug}/{item.name}")
        return {"name": name, "url": url, "status": "OK", "screenshots": 10, "zip": str(zip_path)}

    except Exception as exc:
        return {"name": name, "url": url, "status": "FAILED", "error": f"{type(exc).__name__}: {exc}"}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    for child in WORK.iterdir():
        if child.is_dir():
            for p in child.iterdir():
                if p.is_file(): p.unlink()
            child.rmdir()

    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for idx, (name, url) in enumerate(SITES, start=1):
            print(f"[{idx}/{len(SITES)}] Capturing {name}: {url}", flush=True)
            results.append(capture_site(browser, name, url))
            result = results[-1]
            if result["status"] == "OK":
                print(f"  OK — {result['screenshots']} screenshots → {result['zip']}", flush=True)
            else:
                print(f"  FAILED — {result['error']}", flush=True)
        browser.close()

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

    print("\nCapture complete.", flush=True)
    print(f"Successful site ZIPs: {len(successful)} / {len(SITES)}", flush=True)
    print(f"Bundle: {bundle_path}", flush=True)
    if len(successful) != len(SITES):
        print("Some sites could not be captured; see output/capture_report.txt.", flush=True)
        sys.exit(2)

if __name__ == "__main__":
    main()
