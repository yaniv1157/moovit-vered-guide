#!/usr/bin/env python3
"""
Annotate Moovit Hebrew screenshots with red circles and numbered labels.
Usage: python3 annotate.py
"""

from PIL import Image, ImageDraw, ImageFont
import os

SCREENSHOTS_DIR = "assets/screenshots"
ANNOTATED_DIR = "assets/annotated"
os.makedirs(ANNOTATED_DIR, exist_ok=True)

def draw_circle(draw, cx, cy, radius, color=(220, 30, 30), width=4):
    """Draw a red circle on the image."""
    draw.ellipse(
        [cx - radius, cy - radius, cx + radius, cy + radius],
        outline=color,
        width=width
    )

def draw_label(draw, x, y, number, color=(220, 30, 30)):
    """Draw a numbered label badge."""
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
    except:
        font = ImageFont.load_default()

    text = str(number)
    draw.ellipse([x - 14, y - 14, x + 14, y + 14], fill=color, outline=color)
    draw.text((x, y), text, fill=(255, 255, 255), font=font, anchor="mm")

def annotate_image(filename, annotations, output_name=None):
    img = Image.open(os.path.join(SCREENSHOTS_DIR, filename)).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    for ann in annotations:
        if ann["type"] == "circle":
            draw_circle(draw, ann["x"], ann["y"], ann.get("r", 35))
            if "label" in ann:
                draw_label(draw, ann["x"] + ann.get("r", 35) + 16, ann["y"], ann["label"])

    result = Image.alpha_composite(img, overlay).convert("RGB")
    out_name = output_name or filename
    result.save(os.path.join(ANNOTATED_DIR, out_name))
    print(f"Saved: {out_name}")

# ─── Screen 1: Main Hebrew search page (he-01-main.png) ──────────────────────
annotate_image("he-01-main.png", [
    {"type": "circle", "x": 195, "y": 130, "r": 50, "label": 1},   # Origin field
    {"type": "circle", "x": 195, "y": 170, "r": 50, "label": 2},   # Destination field
    {"type": "circle", "x": 38,  "y": 170, "r": 22, "label": 3},   # Search button
    {"type": "circle", "x": 110, "y": 234, "r": 38, "label": 4},   # App Store button
    {"type": "circle", "x": 245, "y": 234, "r": 38, "label": 5},   # Google Play button
], "he-01-annotated.png")

# ─── Screen 2: Search typing (he-02-search-start.png) ────────────────────────
annotate_image("he-02-search-start.png", [
    {"type": "circle", "x": 195, "y": 132, "r": 55, "label": 1},   # Search field with text
    {"type": "circle", "x": 195, "y": 175, "r": 55, "label": 2},   # First autocomplete result
], "he-02-annotated.png")

# ─── Screen 3: Destination search (he-03-destination.png) ────────────────────
annotate_image("he-03-destination.png", [
    {"type": "circle", "x": 195, "y": 132, "r": 50, "label": 1},   # Origin (filled)
    {"type": "circle", "x": 195, "y": 175, "r": 50, "label": 2},   # Destination field typing
    {"type": "circle", "x": 195, "y": 245, "r": 55, "label": 3},   # First Jerusalem result
], "he-03-annotated.png")

# ─── Screen 4: Results page (he-04-results.png) ───────────────────────────────
annotate_image("he-04-results.png", [
    {"type": "circle", "x": 175, "y": 155, "r": 55, "label": 1},   # From field
    {"type": "circle", "x": 175, "y": 200, "r": 55, "label": 2},   # To field
    {"type": "circle", "x": 52,  "y": 245, "r": 35, "label": 3},   # העדפות button
    {"type": "circle", "x": 282, "y": 245, "r": 42, "label": 4},   # יוצא עכשיו
], "he-04-annotated.png")

# ─── Screen 5: Route options (he-05-routes.png) ───────────────────────────────
annotate_image("he-05-routes.png", [
    {"type": "circle", "x": 195, "y": 636, "r": 55, "label": 1},   # Route 1 (train 733)
    {"type": "circle", "x": 195, "y": 760, "r": 55, "label": 2},   # Route 2 (bus 480)
], "he-05-annotated.png")

print("\nDone! All Hebrew annotated images saved to assets/annotated/")
