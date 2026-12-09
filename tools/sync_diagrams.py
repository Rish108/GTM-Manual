"""
sync_diagrams.py - keeps the manual's diagrams in step with assets/diagrams/*.mmd.

Each diagram lives in one place: a Mermaid text file in assets/diagrams/.
Markdown files show it between two markers:

    <!-- diagram: d08_sizing_logic -->        (or starters/s01_process_flow)
    ```mermaid
    ...copied from assets/diagrams/d08_sizing_logic.mmd...
    ```
    <!-- /diagram -->

Usage (from the repository root):

    python tools/sync_diagrams.py            # copy every .mmd file into the markers
    python tools/sync_diagrams.py --check    # report blocks that are out of date; exit 1 if any
    python tools/sync_diagrams.py --render   # also redraw assets/diagrams/*.png

--render needs Node.js and the Mermaid command-line tool:
    npm install -g @mermaid-js/mermaid-cli     (provides the `mmdc` command)
"""

from __future__ import annotations

import argparse
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
DIAGRAMS = ROOT / "assets" / "diagrams"
FILES = [ROOT / "GTM_STUDY_MANUAL.md", ROOT / "TEMPLATES.md"]
BLOCK = re.compile(r"(<!-- diagram: (?P<name>[\w/-]+) -->\n)(?P<body>.*?)(<!-- /diagram -->)", re.S)


def block_for(name: str) -> str:
    src = DIAGRAMS / f"{name}.mmd"
    if not src.exists():
        raise SystemExit(f"missing diagram source: {src.relative_to(ROOT)}")
    return "```mermaid\n" + src.read_text(encoding="utf-8").strip() + "\n```\n"


def sync(check_only: bool) -> int:
    stale = 0
    for md in FILES:
        if not md.exists():
            continue
        text = md.read_text(encoding="utf-8")

        def repl(m: re.Match) -> str:
            nonlocal stale
            new = block_for(m.group("name"))
            if m.group("body") != new:
                stale += 1
                print(f"{'stale' if check_only else 'updated'}: {md.name} -> {m.group('name')}")
            return m.group(1) + new + m.group(4)

        new_text = BLOCK.sub(repl, text)
        if not check_only and new_text != text:
            md.write_text(new_text, encoding="utf-8")
    return stale


def render() -> None:
    mmdc = shutil.which("mmdc")
    if not mmdc:
        raise SystemExit("mmdc not found: npm install -g @mermaid-js/mermaid-cli")
    for src in sorted(DIAGRAMS.rglob("*.mmd")):
        out = src.with_suffix(".png")
        subprocess.run([mmdc, "-i", str(src), "-o", str(out), "-b", "white", "-w", "1000", "-s", "2", "-q"],
                       check=True)
        print("rendered", out.relative_to(ROOT))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="report out-of-date blocks; change nothing")
    ap.add_argument("--render", action="store_true", help="also redraw the PNG copies with mmdc")
    args = ap.parse_args()
    stale = sync(args.check)
    if args.render:
        render()
    if args.check and stale:
        sys.exit(1)
    print("diagrams in step" if not stale or not args.check else "")


if __name__ == "__main__":
    main()
