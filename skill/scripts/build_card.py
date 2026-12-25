#!/usr/bin/env python3
"""Build a standalone 2.5D lenticular holographic HTML card from a template and image."""

import argparse
import base64
import html
import mimetypes
import os
import re
import sys


def encode_image_data_uri(image_path: str) -> str:
    if image_path.startswith("data:"):
        return image_path
    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Artwork file not found: {image_path}")
    mime, _ = mimetypes.guess_type(image_path)
    mime = mime or "image/png"
    with open(image_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble a standalone 2.5D collectible card HTML file.")
    parser.add_argument("--template", required=True, help="Path to assets/card-template.html")
    parser.add_argument("--image", required=True, help="Path to artwork image (PNG/JPG/WebP) or data URI")
    parser.add_argument("--output", required=True, help="Output standalone HTML path")
    parser.add_argument("--title", default="Liftoff 2027", help="Card main title")
    parser.add_argument("--subtitle", default="愿新的一年闪闪发光。", help="Card subtitle")
    parser.add_argument("--series", default="HOLIDAY UNIVERSE 2026", help="Series tag")
    parser.add_argument("--edition", default="NO. 2027-0001", help="Edition number")
    parser.add_argument("--rarity", default="SSR 典藏", help="Rarity badge text")
    parser.add_argument("--wish", default="新年快乐！愿你在新岁眼里有光，所行皆坦途。", help="Back face blessing")
    parser.add_argument("--emblem", default="✨", help="Single emoji emblem")
    parser.add_argument("--holo-style", choices=["holo", "aurora", "gold", "subtle"], default="holo")
    parser.add_argument("--particle-mode", choices=["snow", "sparks"], default="sparks")
    args = parser.parse_args()

    with open(args.template, "r", encoding="utf-8") as f:
        tpl = f.read()

    data_uri = encode_image_data_uri(args.image)
    replacements = {
        "{{CARD_IMAGE_DATA_URI}}": data_uri,
        "{{CARD_TITLE}}": html.escape(args.title, quote=True),
        "{{CARD_SUBTITLE}}": html.escape(args.subtitle, quote=True),
        "{{CARD_SERIES}}": html.escape(args.series, quote=True),
        "{{CARD_EDITION}}": html.escape(args.edition, quote=True),
        "{{CARD_RARITY}}": html.escape(args.rarity, quote=True),
        "{{CARD_WISH}}": html.escape(args.wish, quote=True),
        "{{CARD_EMBLEM}}": html.escape(args.emblem, quote=True),
        "{{HOLO_STYLE}}": args.holo_style,
        "{{PARTICLE_MODE}}": args.particle_mode,
    }

    out = tpl
    for k, v in replacements.items():
        out = out.replace(k, v)

    leftover = re.findall(r"\{\{[A-Z0-9_]+\}\}", out)
    if leftover:
        print(f"ERROR: Unresolved placeholders: {leftover}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(out)

    print(f"OK: Generated standalone 2.5D card -> {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
