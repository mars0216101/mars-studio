#!/usr/bin/env python3
"""Compose exact Chinese typography over a text-free AI-generated cover background."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


WIDTH, HEIGHT = 1880, 800
BLACK = "#050505"
DEFAULT_ACID = "#B6FF00"
DEFAULT_MAGENTA = "#FF008F"
DEFAULT_CYAN = "#00C9F2"
GRAY = "#606873"

CN_CANDIDATES = [
    ("/System/Library/Fonts/Hiragino Sans GB.ttc", 2),
    ("/System/Library/Fonts/STHeiti Medium.ttc", 1),
    ("/System/Library/Fonts/STHeiti Medium.ttc", 0),
]
LATIN_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/System/Library/Fonts/HelveticaNeue.ttc",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--background", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--basename", required=True)
    parser.add_argument("--masthead", default="职场成长日志")
    parser.add_argument("--date", default="")
    parser.add_argument("--title-line", action="append", required=True)
    parser.add_argument("--highlight-index", type=int, default=-1)
    parser.add_argument("--bullet", action="append", default=[])
    parser.add_argument("--top-label", default="")
    parser.add_argument("--bottom-label", default="")
    parser.add_argument("--accent", default=DEFAULT_ACID)
    parser.add_argument("--magenta", default=DEFAULT_MAGENTA)
    parser.add_argument("--cyan", default=DEFAULT_CYAN)
    parser.add_argument("--wash-start", type=int, default=760)
    parser.add_argument("--wash-end", type=int, default=1130)
    return parser.parse_args()


def cn_font(size: int) -> ImageFont.FreeTypeFont:
    for path, index in CN_CANDIDATES:
        try:
            return ImageFont.truetype(path, size, index=index)
        except OSError:
            continue
    raise SystemExit("No supported macOS Simplified Chinese font found.")


def latin_font(size: int) -> ImageFont.FreeTypeFont:
    for path in LATIN_CANDIDATES:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def fit_cn(draw: ImageDraw.ImageDraw, text: str, max_width: int, preferred_size: int) -> ImageFont.FreeTypeFont:
    size = preferred_size
    while size >= 42:
        font = cn_font(size)
        box = draw.textbbox((0, 0), text, font=font, stroke_width=1)
        if box[2] - box[0] <= max_width:
            return font
        size -= 2
    raise SystemExit(f"Title line is too long for the cover: {text}")


def add_white_wash(image: Image.Image, start: int, end: int) -> Image.Image:
    if not 0 <= start < end <= WIDTH:
        raise SystemExit("wash bounds must satisfy 0 <= start < end <= 1880")
    wash = Image.new("RGBA", (WIDTH, HEIGHT), (255, 255, 255, 0))
    draw = ImageDraw.Draw(wash)
    for x in range(end):
        if x <= start:
            alpha = 247
        else:
            alpha = round(247 * ((end - x) / (end - start)) ** 1.25)
        draw.line((x, 0, x, HEIGHT), fill=(255, 255, 255, alpha))
    return Image.alpha_composite(image.convert("RGBA"), wash)


def main() -> None:
    args = parse_args()
    if not args.background.is_file():
        raise SystemExit(f"Background not found: {args.background}")
    if not 2 <= len(args.title_line) <= 4:
        raise SystemExit("Use 2 to 4 --title-line values.")
    if len(args.bullet) > 3:
        raise SystemExit("Use at most 3 --bullet values.")

    background = Image.open(args.background).convert("RGB")
    image = ImageOps.fit(background, (WIDTH, HEIGHT), method=Image.Resampling.LANCZOS)
    image = add_white_wash(image, args.wash_start, args.wash_end)
    draw = ImageDraw.Draw(image)
    left = 54

    # Masthead.
    for i in range(3):
        x = left + i * 16
        draw.polygon([(x + 9, 42), (x + 20, 42), (x + 10, 66), (x - 1, 66)], fill=args.accent)
    draw.text((113, 39), args.masthead, font=cn_font(25), fill=BLACK)
    date_x = 113 + max(180, draw.textbbox((0, 0), args.masthead, font=cn_font(25))[2])
    if args.date:
        draw.text((date_x, 45), args.date, font=latin_font(18), fill=GRAY)
    rule_x = min(date_x + 180, 540)
    draw.line((rule_x, 55, 800, 55), fill=args.accent, width=3)
    for i in range(4):
        x = 818 + i * 15
        draw.rectangle((x, 51, x + 6, 57), fill=args.accent)

    # Headline.
    size_map = {
        2: [105, 125],
        3: [80, 106, 116],
        4: [71, 105, 75, 112],
    }
    highlight = args.highlight_index
    if highlight < 0:
        highlight += len(args.title_line)
    if not 0 <= highlight < len(args.title_line):
        raise SystemExit("--highlight-index is outside the title-line range.")

    y = 98
    for index, (line, preferred_size) in enumerate(zip(args.title_line, size_map[len(args.title_line)])):
        font = fit_cn(draw, line, 875, preferred_size)
        box = draw.textbbox((left, y), line, font=font, stroke_width=1)
        if index == highlight:
            draw.rounded_rectangle(
                (left - 7, box[1] - 1, box[2] + 15, box[3] + 8),
                radius=3,
                fill=args.accent,
            )
        draw.text((left, y), line, font=font, fill=BLACK, stroke_width=1, stroke_fill=BLACK)
        y += font.size + 12

    # Supporting lines stay in the safe bottom area.
    if args.bullet:
        bullet_start = 625 if len(args.bullet) == 3 else 660
        font = cn_font(27)
        for index, line in enumerate(args.bullet):
            by = bullet_start + index * 47
            draw.ellipse((left, by + 9, left + 13, by + 22), fill=args.magenta)
            draw.text((left + 30, by), line, font=font, fill=BLACK)

    # Optional original micro-labels; never required.
    micro = latin_font(14)
    if args.top_label:
        draw.text((1425, 71), args.top_label, font=micro, fill=args.magenta)
        draw.line((1425, 96, 1695, 96), fill=args.magenta, width=2)
    if args.bottom_label:
        draw.text((1605, 707), args.bottom_label, font=micro, fill=args.cyan)
        draw.line((1605, 731, 1785, 731), fill=args.accent, width=2)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    png = args.out_dir / f"{args.basename}_公众号封面_2.35比1.png"
    jpg = args.out_dir / f"{args.basename}_公众号封面_2.35比1.jpg"
    final = image.convert("RGB")
    final.save(png, "PNG", optimize=True)
    final.save(jpg, "JPEG", quality=96, subsampling=0, optimize=True)
    print(f"PNG={png}")
    print(f"JPG={jpg}")
    print(f"SIZE={WIDTH}x{HEIGHT}")


if __name__ == "__main__":
    main()
