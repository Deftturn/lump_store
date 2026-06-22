#!/usr/bin/env python3
"""Transform MACLAM logo: circular crop + glassmorphism background."""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def create_glass_background(size: int) -> Image.Image:
    """Build a frosted-glass backdrop matching warm gold brand tones."""
    base = Image.new("RGBA", (size, size))
    draw = ImageDraw.Draw(base)

    # Warm gradient backdrop (gold / cream / soft amber)
    for y in range(size):
        t = y / size
        r = int(220 + 20 * (1 - t))
        g = int(195 + 25 * (1 - t))
        b = int(150 + 30 * t)
        draw.line([(0, y), (size, y)], fill=(r, g, b, 255))

    # Soft radial glow in center
    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    cx, cy = size // 2, size // 2
    for radius in range(size // 2, 0, -4):
        alpha = int(18 * (1 - radius / (size // 2)))
        glow_draw.ellipse(
            [cx - radius, cy - radius, cx + radius, cy + radius],
            fill=(255, 248, 230, alpha),
        )

    base = Image.alpha_composite(base, glow)
    base = base.filter(ImageFilter.GaussianBlur(radius=size // 18))

    # Frosted glass overlay
    frost = Image.new("RGBA", (size, size), (255, 255, 255, 95))
    base = Image.alpha_composite(base, frost)

    # Specular highlight (top-left shine)
    highlight = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    hl_draw = ImageDraw.Draw(highlight)
    hl_draw.ellipse(
        [size * 0.08, size * 0.05, size * 0.72, size * 0.55],
        fill=(255, 255, 255, 55),
    )
    highlight = highlight.filter(ImageFilter.GaussianBlur(radius=size // 14))
    base = Image.alpha_composite(base, highlight)

    # Subtle inner rim shadow for depth
    rim = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    rim_draw = ImageDraw.Draw(rim)
    margin = size * 0.04
    rim_draw.ellipse(
        [margin, margin, size - margin, size - margin],
        outline=(180, 150, 90, 70),
        width=max(2, size // 120),
    )
    base = Image.alpha_composite(base, rim)

    return base


def extract_foreground(img: Image.Image, threshold: int = 240) -> Image.Image:
    """Keep logo pixels; make near-white background transparent."""
    rgba = img.convert("RGBA")
    data = np.array(rgba)
    r, g, b, a = data.T
    white_mask = (r > threshold) & (g > threshold) & (b > threshold)
    data[..., 3][white_mask.T] = 0
    return Image.fromarray(data)


def main() -> None:
    src = Path(
        "/Users/defturn/.cursor/projects/Users-defturn-Desktop-lumi-lamps-images/assets/"
        "photo_2026-06-22_09-27-27-b3beac63-fc78-413f-bf2e-69738c574db0.png"
    )
    out = Path("/Users/defturn/Desktop/lumi-lamps/images/maclaim-glassy-circle.png")

    original = Image.open(src).convert("RGBA")
    w, h = original.size
    size = min(w, h)

    # Center-crop to square
    left = (w - size) // 2
    top = (h - size) // 2
    square = original.crop((left, top, left + size, top + size))

    # Circular mask
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size - 1, size - 1], fill=255)

    # Compose: glass background + logo foreground
    glass = create_glass_background(size)
    foreground = extract_foreground(square)
    result = Image.alpha_composite(glass, foreground)

    # Apply circle clip
    result.putalpha(mask)

    # Outer soft edge anti-alias via slight blur on alpha
    alpha = result.split()[3].filter(ImageFilter.GaussianBlur(radius=0.8))
    result.putalpha(alpha)

    result.save(out, "PNG", optimize=True)
    print(f"Saved: {out} ({size}x{size})")


if __name__ == "__main__":
    main()
