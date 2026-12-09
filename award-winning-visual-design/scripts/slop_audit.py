#!/usr/bin/env python3
"""Aggressive Deterministic Anti-Slop AST/CSS/DOM Linter (v2.0)."""
import re
import sys
from pathlib import Path

LINE_RULES = [
    (r"font-family:[^;]*\b(Inter|Roboto|Open Sans|Poppins|Space Grotesk)\b", "Banned default AI font family"),
    (r"#000000\b|#000\b", "Raw pure black (#000000); use hue-tinted OKLCH dark neutral"),
    (r"#ffffff\b|#fff\b", "Raw pure white (#FFFFFF); use hue-tinted OKLCH light neutral"),
    (r"\b(Supercharge|Unleash|Elevate|Revolutionize|Delve|Seamless|Next-gen|Game-changing|All-in-one)\b", "Banned LLM buzzword"),
    (r"Not\s+\w+\.\s+Not\s+\w+\.\s+Just\s+\w+", "Banned contrarian triplet copy formula"),
    (r"transition:\s*all\b", "Banned 'transition: all'; transition only GPU-composited properties"),
    (r"border-left:\s*[3-9]px\s+solid", "Banned thick side-tab accent stripe"),
    (r"John Doe|Jane Smith|Acme Corp|Lorem ipsum", "Placeholder dummy data detected"),
    (r"""<(span|div|p|small|label)\b[^>]*class=["'][^"']*\b(rounded-full|badge|pill|chip)\b""", "Banned pill badge on non-button element; use monospace index prefix or [ ] brackets"),
    (r"border-radius:\s*9999px", "Check pill radius: allowed ONLY on primary buttons or single floating navbar"),
]

FILE_RULES = [
    (r"grid-cols-3[\s\S]{0,400}rounded-(xl|2xl|3xl)[\s\S]{0,200}(shadow|border)", "Banned 3-column rounded card-grid spam; use Pattern 1 (Hairline Ledger) in references/wire-blueprints.md"),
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
            for pattern, msg in LINE_RULES:
                if re.search(pattern, line, re.IGNORECASE):
                    print(f"[SLOP] {f}:{idx} -> {msg}")
                    issues += 1
        for pattern, msg in FILE_RULES:
            if re.search(pattern, text, re.IGNORECASE):
                print(f"[SLOP] {f} -> {msg}")
                issues += 1
    if issues == 0:
        print("PASS: Zero anti-slop violations detected.")
    return 1 if issues else 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 slop_audit.py <file_or_directory>")
        sys.exit(2)
    sys.exit(audit_path(Path(sys.argv[1])))
