#!/usr/bin/env python3
"""Render the original 22SHOW SVG to a high-resolution PNG."""
from pathlib import Path
import argparse
import cairosvg

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "logo" / "logo-full.svg"
DEFAULT_OUTPUT = ROOT / "dist" / "22show-logo-16k.png"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, default=16384, help="output width and height in pixels")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    if args.size < 1 or args.size > 16384:
        parser.error("--size must be between 1 and 16384")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    cairosvg.svg2png(
        url=str(DEFAULT_SOURCE),
        write_to=str(args.output),
        output_width=args.size,
        output_height=args.size,
    )
    print(f"Created {args.output} ({args.size} x {args.size})")

if __name__ == "__main__":
    main()
