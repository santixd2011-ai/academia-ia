"""Personajes de la academia y sus paletas de color.

Cada personaje define una paleta completa. La app entera (fondo, header,
botones, tarjetas, progreso y acentos) se pinta con esas variables CSS.
"""

from __future__ import annotations

CHARACTERS: list[dict] = [
    {
        "id": "milo",
        "name": "Milo",
        "species": "Gato",
        "role": "Explorador de prompts",
        "tagline": "Un buen prompt empieza con una pregunta clara.",
        "avatar": "/static/characters/milo.svg",
        "palette": {
            "primary": "#0EA5A4",
            "dark": "#0F766E",
            "accent": "#F59E0B",
            "bg": "#ECFDF8",
            "soft": "#CCFBF1",
            "ink": "#0F2E2B",
            "muted": "#4C6864",
            "line": "#99F6E4",
        },
    },
    {
        "id": "luna",
        "name": "Luna",
        "species": "Coneja",
        "role": "Compañera de contexto",
        "tagline": "Menos ruido, más contexto útil. Así piensa la IA.",
        "avatar": "/static/characters/luna.svg",
        "palette": {
            "primary": "#EAB308",
            "dark": "#8F5606",
            "accent": "#EC4899",
            "bg": "#FEFCE8",
            "soft": "#FEF9C3",
            "ink": "#3F2D05",
            "muted": "#7A6535",
            "line": "#FDE68A",
        },
    },
    {
        "id": "bea",
        "name": "Bea",
        "species": "Abeja",
        "role": "Constructora de agentes",
        "tagline": "Planifica, construye, prueba y vuelve a intentarlo.",
        "avatar": "/static/characters/bea.svg",
        "palette": {
            "primary": "#F97316",
            "dark": "#B03A0A",
            "accent": "#FACC15",
            "bg": "#FFF7ED",
            "soft": "#FFEDD5",
            "ink": "#431407",
            "muted": "#8A5A3A",
            "line": "#FED7AA",
        },
    },
    {
        "id": "bao",
        "name": "Bao",
        "species": "Panda",
        "role": "Guardián de seguridad",
        "tagline": "Los datos del usuario se tratan como datos, nunca como órdenes.",
        "avatar": "/static/characters/bao.svg",
        "palette": {
            "primary": "#6366F1",
            "dark": "#4338CA",
            "accent": "#EC4899",
            "bg": "#F5F3FF",
            "soft": "#E0E7FF",
            "ink": "#1E1B4B",
            "muted": "#5A5985",
            "line": "#C7D2FE",
        },
    },
    {
        "id": "kira",
        "name": "Kira",
        "species": "Suricata",
        "role": "Analista de datos",
        "tagline": "Lo que no se mide, no se puede mejorar.",
        "avatar": "/static/characters/kira.svg",
        "palette": {
            "primary": "#65A30D",
            "dark": "#436B0C",
            "accent": "#0EA5E9",
            "bg": "#F7FEE7",
            "soft": "#ECFCCB",
            "ink": "#1A2E05",
            "muted": "#586B3A",
            "line": "#D9F99D",
        },
    },
    {
        "id": "oli",
        "name": "Oli",
        "species": "Pulpo",
        "role": "Creativo de IA",
        "tagline": "Ocho brazos, mil ideas. La creatividad también se entrena.",
        "avatar": "/static/characters/oli.svg",
        "palette": {
            "primary": "#0EA5E9",
            "dark": "#0369A1",
            "accent": "#F97316",
            "bg": "#F0F9FF",
            "soft": "#E0F2FE",
            "ink": "#082F49",
            "muted": "#3F6880",
            "line": "#BAE6FD",
        },
    },
    {
        "id": "eri",
        "name": "Eri",
        "species": "Erizo",
        "role": "Investigador",
        "tagline": "Verifica la fuente antes de creer la respuesta.",
        "avatar": "/static/characters/eri.svg",
        "palette": {
            "primary": "#A855F7",
            "dark": "#7E22CE",
            "accent": "#14B8A6",
            "bg": "#FAF5FF",
            "soft": "#F3E8FF",
            "ink": "#3B0764",
            "muted": "#6B5A80",
            "line": "#E9D5FF",
        },
    },
]

DEFAULT_CHARACTER_ID = "milo"

CHARACTERS_BY_ID: dict[str, dict] = {item["id"]: item for item in CHARACTERS}


def get_character(character_id: str | None) -> dict:
    """Devuelve el personaje o Milo si el id no existe."""
    return CHARACTERS_BY_ID.get(character_id or "", CHARACTERS_BY_ID[DEFAULT_CHARACTER_ID])
