"""Auditoría de contraste WCAG 2.2 AA para cada paleta de personaje."""

from characters import CHARACTERS


def srgb_to_linear(channel: float) -> float:
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4


def luminance(hex_color: str) -> float:
    value = hex_color.lstrip("#")
    r, g, b = (int(value[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return (
        0.2126 * srgb_to_linear(r)
        + 0.7152 * srgb_to_linear(g)
        + 0.0722 * srgb_to_linear(b)
    )


def contrast(fg: str, bg: str) -> float:
    light, dark = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def blend(fg: str, bg: str, alpha: float) -> str:
    f = fg.lstrip("#")
    b = bg.lstrip("#")
    channels = []
    for i in (0, 2, 4):
        fv = int(f[i:i + 2], 16)
        bv = int(b[i:i + 2], 16)
        channels.append(round(fv * alpha + bv * (1 - alpha)))
    return "#" + "".join(f"{c:02X}" for c in channels)


def deep(hex_color: str, amount: float = 0.22) -> str:
    """Simula color-mix(dark 78%, #0b1220) del degradado del header."""
    return blend("#0b1220", hex_color, amount)


PAIRS = [
    ("texto muted sobre fondo", lambda p: (p["muted"], p["bg"], 4.5)),
    ("texto muted sobre tarjeta", lambda p: (p["muted"], "#FFFFFF", 4.5)),
    ("texto ink sobre fondo", lambda p: (p["ink"], p["bg"], 4.5)),
    ("botón: blanco sobre brand-dark", lambda p: ("#FFFFFF", p["dark"], 4.5)),
    ("header: blanco sobre brand-dark", lambda p: ("#FFFFFF", p["dark"], 4.5)),
    ("header: blanco sobre extremo oscuro", lambda p: ("#FFFFFF", deep(p["dark"]), 4.5)),
    ("header: 90% blanco sobre brand-dark", lambda p: (blend("#FFFFFF", p["dark"], 0.9), p["dark"], 4.5)),
    ("header: 90% blanco (IA) sobre brand-dark", lambda p: (blend("#FFFFFF", p["dark"], 0.9), p["dark"], 4.5)),
    ("chip: brand-dark sobre soft", lambda p: (p["dark"], p["soft"], 4.5)),
    ("nav activo: brand-dark sobre blanco", lambda p: (p["dark"], "#FFFFFF", 4.5)),
]

failures = 0
for character in CHARACTERS:
    palette = character["palette"]
    print(f"\n{character['name']} ({character['id']})")
    for label, resolver in PAIRS:
        fg, bg, target = resolver(palette)
        ratio = contrast(fg, bg)
        ok = ratio >= target
        failures += 0 if ok else 1
        print(f"  {'OK  ' if ok else 'FALLA'} {ratio:5.2f}:1  {label}  ({fg} / {bg})")

print(f"\nPares por debajo de AA: {failures}")
