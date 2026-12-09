#!/usr/bin/env python3
"""Deterministic Anti-Slop Static Linter for Design Studio Engine."""
import re
import sys
from pathlib import Path

BANNED_PATTERNS = [
    (r"font-family:[^;]*\b(Inter|Roboto|Open Sans|Poppins|Space Grotesk)\b", "Banned default AI font family detected"),
    (r"#000000\b|#000\b", "Raw pure black (#000000) detected; use hue-tinted OKLCH dark neutral"),
    (r"#ffffff\b|#fff\b", "Raw pure white (#FFFFFF) detected; use hue-tinted OKLCH light neutral"),
    (r"\b(Supercharge|Unleash|Elevate|Revolutionize|Delve|Seamless|Next-gen|Game-changing|All-in-one)\b", "Banned AI hype buzzword in copy"),
    (r"Not\s+\w+\.\s+Not\s+\w+\.\s+Just\s+\w+", "Banned contrarian triplet copy formula"),
    (r"transition:\s*all\b", "Banned 'transition: all'; animate only GPU-composited properties"),
    (r"border-left:\s*[3-9]px\s+solid", "Banned thick side-tab accent stripe"),
    (r"John Doe|Jane Smith|Acme Corp|Lorem ipsum", "Placeholder dummy data detected"),
]

TARGET_EXTS = {".html", ".css", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte"}

def audit_path(target: Path) -> int:
    files = [target] if target.is_file() else [
        p for p in target.rglob("*") if p.suffix in TARGET_EXTS and "node_modules" not in p.parts
    ]
    issues = 0
    for f in files:
        text = f.read_text(encoding="utf-8", errors="ignore")
        for idx, line in enumerate(text.splitlines(), 1):
            for pattern, msg in BANNED_PATTERNS:
                if re.search(pattern, line, re.IGNORECASE):
                    print(f"[SLOP] {f}:{idx} -> {msg}")
                    issues += 1
    if issues == 0:
        print("PASS: Zero static anti-slop violations detected.")
    return 1 if issues else 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 slop_audit.py <file_or_directory>")
        sys.exit(2)
    sys.exit(audit_path(Path(sys.argv[1])))
