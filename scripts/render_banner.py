"""Render the GitHub Safe Push banner with real fonts. No diffusion."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "banner.png"

W, H = 2400, 1260
BG = (14, 16, 18)
TITLE = (245, 246, 247)
RULE = (184, 149, 74)
SUB = (168, 170, 173)

TITLE_TEXT = "GITHUB SAFE PUSH"
SUB_TEXT = "leak-proof remotes  ·  ignored secrets  ·  professional ship"


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def main() -> None:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    title_font = font(r"C:\Windows\Fonts\segoeuib.ttf", 148)
    sub_font = font(r"C:\Windows\Fonts\segoeui.ttf", 42)

    tb = draw.textbbox((0, 0), TITLE_TEXT, font=title_font)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    tx = (W - tw) // 2
    ty = H // 2 - 130
    draw.text((tx, ty), TITLE_TEXT, font=title_font, fill=TITLE)

    rule_y = ty + th + 72
    inset = 420
    draw.rectangle((inset, rule_y, W - inset, rule_y + 6), fill=RULE)

    sb = draw.textbbox((0, 0), SUB_TEXT, font=sub_font)
    sw = sb[2] - sb[0]
    draw.text(((W - sw) // 2, rule_y + 40), SUB_TEXT, font=sub_font, fill=SUB)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.size} {OUT.stat().st_size} bytes")
    print("title", TITLE_TEXT)
    print("sub", SUB_TEXT)


if __name__ == "__main__":
    main()
