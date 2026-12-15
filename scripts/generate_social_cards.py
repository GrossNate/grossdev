#!/usr/bin/env python3

"""Generate social preview PNGs for flagged Zola page bundles."""

from __future__ import annotations

import argparse
import re
import tomllib
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont, ImageText


WIDTH = 1200
HEIGHT = 630

BACKGROUND = "#dddddd"
FOREGROUND = "#222222"

SIDE_PADDING = 72
TOP_PADDING = 64
BOTTOM_PADDING = 46

TITLE_MAX_SIZE = 104
TITLE_MIN_SIZE = 64
TITLE_WEIGHT = 700
TITLE_GAP = 32

DESCRIPTION_SIZE = 48
DESCRIPTION_WEIGHT = 400
DESCRIPTION_LINE_GAP = 12
DESCRIPTION_MAX_LINES = 4

TAGLINE_SIZE = 56
TAGLINE_WEIGHT = 700
CONTENT_TO_TAGLINE_GAP = 32

ELLIPSIS = "…"


def parse_front_matter(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("+++\n"):
        raise ValueError(f"{path}: expected TOML front matter starting with +++")

    end = text.find("\n+++", 4)
    if end == -1:
        raise ValueError(f"{path}: missing closing +++ in front matter")

    return tomllib.loads(text[4:end])


def variable_font(font_path: Path, size: int, weight: int) -> ImageFont.FreeTypeFont:
    font = ImageFont.truetype(str(font_path), size=size)

    # Nunito Sans' variable axes, in the order defined by its Google Fonts file:
    # YTLC, optical size, width, weight.
    font.set_variation_by_axes([540, 14, 100, weight])
    return font


def plain_title(title: str) -> str:
    """Remove common Markdown inline formatting from the title."""
    title = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", title)
    title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", title)
    title = re.sub(r"`{1,3}(.*?)`{1,3}", r"\1", title)
    title = re.sub(r"(\*\*|__|\*|_|~~)", "", title)
    return " ".join(title.split())


def fit_title(
    draw: ImageDraw.ImageDraw,
    title: str,
    font_path: Path,
    max_width: int,
) -> tuple[str, ImageFont.FreeTypeFont]:
    """Shrink a title to 64 px, then ellipsize it if it still does not fit."""
    for size in range(TITLE_MAX_SIZE, TITLE_MIN_SIZE - 1, -2):
        font = variable_font(font_path, size, TITLE_WEIGHT)
        if draw.textlength(title, font=font) <= max_width:
            return title, font

    font = variable_font(font_path, TITLE_MIN_SIZE, TITLE_WEIGHT)
    shortened = title.rstrip()

    while shortened and draw.textlength(shortened + ELLIPSIS, font=font) > max_width:
        shortened = shortened[:-1].rstrip()

    return shortened + ELLIPSIS, font


def ellipsize_line(
    line: str,
    draw: ImageDraw.ImageDraw,
    font: ImageFont.FreeTypeFont,
    max_width: int,
) -> str:
    line = line.rstrip()
    while line and draw.textlength(line + ELLIPSIS, font=font) > max_width:
        line = line[:-1].rstrip()
    return line + ELLIPSIS


def make_card(
    title: str,
    description: str,
    output_path: Path,
    font_path: Path,
) -> None:
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(image)

    max_text_width = WIDTH - 2 * SIDE_PADDING

    title_text, title_font = fit_title(
        draw,
        title,
        font_path,
        max_text_width,
    )
    title_bbox = draw.textbbox((0, 0), title_text, font=title_font)
    title_height = title_bbox[3] - title_bbox[1]
    title_y = TOP_PADDING - title_bbox[1]

    draw.text(
        (SIDE_PADDING, title_y),
        title_text,
        fill=FOREGROUND,
        font=title_font,
    )

    description_font = variable_font(
        font_path,
        DESCRIPTION_SIZE,
        DESCRIPTION_WEIGHT,
    )
    description_y = TOP_PADDING + title_height + TITLE_GAP

    tagline = "Gross.dev"
    tagline_font = variable_font(font_path, TAGLINE_SIZE, TAGLINE_WEIGHT)
    tagline_bbox = draw.textbbox((0, 0), tagline, font=tagline_font)
    tagline_height = tagline_bbox[3] - tagline_bbox[1]
    tagline_width = draw.textlength(tagline, font=tagline_font)
    tagline_y = HEIGHT - BOTTOM_PADDING - tagline_height - tagline_bbox[1]

    line_bbox = draw.textbbox((0, 0), "Ag", font=description_font)
    line_height = line_bbox[3] - line_bbox[1]
    description_box_height = (
        DESCRIPTION_MAX_LINES * line_height
        + (DESCRIPTION_MAX_LINES - 1) * DESCRIPTION_LINE_GAP
    )
    available_height = min(
        description_box_height,
        tagline_y - CONTENT_TO_TAGLINE_GAP - description_y,
    )

    if available_height > 0 and description.strip():
        description_text = ImageText.Text(
            description.strip(),
            font=description_font,
            spacing=DESCRIPTION_LINE_GAP,
        )
        overflow = description_text.wrap(
            width=max_text_width,
            height=available_height,
        )
        lines = description_text.text.splitlines()[:DESCRIPTION_MAX_LINES]

        if overflow is not None and lines:
            lines[-1] = ellipsize_line(
                lines[-1],
                draw,
                description_font,
                max_text_width,
            )

        draw.multiline_text(
            (SIDE_PADDING, description_y),
            "\n".join(lines),
            fill=FOREGROUND,
            font=description_font,
            spacing=DESCRIPTION_LINE_GAP,
        )

    tagline_x = WIDTH - SIDE_PADDING - int(tagline_width)
    draw.text(
        (tagline_x, tagline_y),
        tagline,
        fill=FOREGROUND,
        font=tagline_font,
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path, format="PNG", optimize=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--content-dir", type=Path, required=True)
    parser.add_argument("--font", type=Path, required=True)
    args = parser.parse_args()

    if not args.font.is_file():
        raise FileNotFoundError(f"Nunito Sans font not found: {args.font}")

    markdown_files = sorted(args.content_dir.rglob("*.md"))
    for markdown_path in markdown_files:
        metadata = parse_front_matter(markdown_path)
        extra = metadata.get("extra", {})

        if not isinstance(extra, dict) or extra.get("generate_social_card") is not True:
            continue

        if markdown_path.name != "index.md":
            raise ValueError(
                f"{markdown_path}: generated cards require a page bundle "
                "with its Markdown file named index.md"
            )

        title = metadata.get("title")
        description = metadata.get("description")
        if not isinstance(title, str) or not title.strip():
            raise ValueError(f"{markdown_path}: missing a non-empty title")
        if not isinstance(description, str) or not description.strip():
            raise ValueError(f"{markdown_path}: missing a non-empty description")

        output_path = markdown_path.parent / "social_card.png"
        make_card(
            title=plain_title(title),
            description=description.strip(),
            output_path=output_path,
            font_path=args.font,
        )
        print(f"Generated {output_path}")


if __name__ == "__main__":
    main()
