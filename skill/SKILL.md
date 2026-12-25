---
name: collectible-25d-card
description: Generate interactive 2.5D rotating lenticular and holographic collectible cards (OpenRouter Universe style) as standalone HTML files from user photos, annual stats, or holiday themes. Use when the user asks to create a 2.5D card, holographic/lenticular trading card, Christmas or New Year greeting card, year-in-review wrap-up card, or turn personal photos, keywords, or app summary screenshots into an interactive 3D-tilting collectible card.
---

# Collectible 2.5D Card

Turn user photos, annual highlights, or holiday themes into a standalone, interactive 2.5D rotating collectible card with lenticular ribs, holographic foil glare, retro pixel-art stepped 3D title, 6 audience copy presets, real-photo stylization filters, artistic diagonal 2027 watermarked back face, ambient aura and sparkle micro-effects, restore/reset controls, and 900x1200 PNG poster export.

## Workflow

1. Gather user inputs (photo, annual stats/keywords, or app summary screenshot) and distill `title`, `subtitle`, `rarity`, `edition`, `series`, `wish`, `emblem`, `holo_style`, and `particle_mode`.
2. Use the user's photo directly or invoke the host agent's native image generation tool at 3:4 portrait ratio (text-free, no watermarks, darker bottom 22% for HUD legibility).
3. Run `python3 scripts/build_card.py --template assets/card-template.html --image <artwork> --output <card.html> ...` to embed the image as Base64 and output a standalone HTML file.
