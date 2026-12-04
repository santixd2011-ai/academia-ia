"""Identidad visual y pedagógica de cada Mentor animal.

Cada mentor es, a efectos de la app, **la marca de la aplicación**: su nombre
aparece en el título, el HUD y la ruta; su paleta pinta toda la interfaz; y su
dominio decide qué se enseña en sus niveles.

Todo es dato puro (sin Jinja ni SQLAlchemy) para poder importarse desde
``models.py``, ``main.py`` y las plantillas sin dependencias circulares.
"""

from __future__ import annotations

from typing import Any

MENTORS: dict[str, dict[str, Any]] = {
    "Gatito": {
        "key": "Gatito",
        "emoji": "🐱",
        "name": "Gatito",
        "app_name": "Gatito",
        "role": "Mentor de Prompts e IA local",
        "domain": "Prompts, IA local y estudio",
        "tagline": "Un buen prompt empieza con una pregunta clara.",
        "welcome": "¡Miau! Hoy vas a aprender a pedirle cosas a la IA sin depender de la nube.",
        "gradient": "from-amber-300 via-orange-300 to-rose-300",
        "ring": "ring-amber-300",
        "chip": "bg-amber-100 text-amber-800",
        "palette": {
            "primary": "#F59E0B",
            "dark": "#B45309",
            "accent": "#FB7185",
            "bg": "#FFFBEB",
            "soft": "#FEF3C7",
            "ink": "#451A03",
            "muted": "#92400E",
            "line": "#FDE68A",
        },
    },
    "Abeja": {
        "key": "Abeja",
        "emoji": "🐝",
        "name": "Abeja",
        "app_name": "Abeja",
        "role": "Mentora de Automatización y Agentes",
        "domain": "Automatización, correo y agentes",
        "tagline": "Si lo haces tres veces, se puede automatizar.",
        "welcome": "¡Bzzz! Vamos a hacer que las apps trabajen por ti mientras tomas un té.",
        "gradient": "from-yellow-300 via-amber-300 to-orange-300",
        "ring": "ring-amber-300",
        "chip": "bg-orange-100 text-orange-800",
        "palette": {
            "primary": "#F97316",
            "dark": "#C2410C",
            "accent": "#FACC15",
            "bg": "#FFF7ED",
            "soft": "#FFEDD5",
            "ink": "#431407",
            "muted": "#9A3412",
            "line": "#FED7AA",
        },
    },
    "Pulpo": {
        "key": "Pulpo",
        "emoji": "🐙",
        "name": "Pulpo",
        "app_name": "Pulpo",
        "role": "Mentor de Visión y Creatividad",
        "domain": "Imágenes, visión y creatividad",
        "tagline": "Ocho brazos, mil ideas: la creatividad también se entrena.",
        "welcome": "¡Blub! Hoy le enseñamos a la IA a mirar imágenes y a crear con criterio.",
        "gradient": "from-violet-300 via-purple-300 to-cyan-300",
        "ring": "ring-violet-300",
        "chip": "bg-violet-100 text-violet-800",
        "palette": {
            "primary": "#8B5CF6",
            "dark": "#6D28D9",
            "accent": "#22D3EE",
            "bg": "#F5F3FF",
            "soft": "#EDE9FE",
            "ink": "#2E1065",
            "muted": "#6D28D9",
            "line": "#DDD6FE",
        },
    },
    "Luna": {
        "key": "Luna",
        "emoji": "🐰",
        "name": "Luna",
        "app_name": "Luna",
        "role": "Mentora de Contexto",
        "domain": "Contexto y lectura crítica",
        "tagline": "Menos ruido, más contexto útil.",
        "welcome": "¡Hola! Vamos a darle a la IA el contexto justo para que acierte.",
        "gradient": "from-yellow-200 via-amber-200 to-pink-200",
        "ring": "ring-yellow-300",
        "chip": "bg-yellow-100 text-yellow-800",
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
    "Bao": {
        "key": "Bao",
        "emoji": "🐼",
        "name": "Bao",
        "app_name": "Bao",
        "role": "Guardián de Seguridad",
        "domain": "Seguridad y datos",
        "tagline": "Los datos del usuario se tratan como datos, nunca como órdenes.",
        "welcome": "Hola. Antes de correr, aprendamos a no dejar la puerta abierta.",
        "gradient": "from-indigo-300 via-blue-300 to-cyan-300",
        "ring": "ring-indigo-300",
        "chip": "bg-indigo-100 text-indigo-800",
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
    "Kira": {
        "key": "Kira",
        "emoji": "🦡",
        "name": "Kira",
        "app_name": "Kira",
        "role": "Analista de Datos",
        "domain": "Datos y métricas",
        "tagline": "Lo que no se mide, no se puede mejorar.",
        "welcome": "¡Vamos a mirar los números! Sin datos, solo hay opiniones.",
        "gradient": "from-lime-300 via-green-300 to-emerald-300",
        "ring": "ring-lime-300",
        "chip": "bg-lime-100 text-lime-800",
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
    "Oli": {
        "key": "Oli",
        "emoji": "🐙",
        "name": "Oli",
        "app_name": "Oli",
        "role": "Creativo de IA",
        "domain": "Creatividad visual",
        "tagline": "Ocho brazos, mil ideas.",
        "welcome": "¡Hola! Hoy convertimos ideas sueltas en imágenes que se entienden.",
        "gradient": "from-sky-300 via-cyan-300 to-teal-300",
        "ring": "ring-sky-300",
        "chip": "bg-sky-100 text-sky-800",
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
    "Eri": {
        "key": "Eri",
        "emoji": "🦔",
        "name": "Eri",
        "app_name": "Eri",
        "role": "Investigador",
        "domain": "Investigación y fuentes",
        "tagline": "Verifica la fuente antes de creer la respuesta.",
        "welcome": "Hola. Hoy aprendemos a comprobar antes de repetir.",
        "gradient": "from-fuchsia-300 via-purple-300 to-indigo-300",
        "ring": "ring-fuchsia-300",
        "chip": "bg-fuchsia-100 text-fuchsia-800",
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
}

DEFAULT_MENTOR = "Gatito"


def mentor_key(value: Any) -> str:
    """Normaliza ``Mentor``/NAME/value a la clave canónica del diccionario."""
    if value is None:
        return DEFAULT_MENTOR
    name = getattr(value, "value", value)
    text = str(name)
    if text in MENTORS:
        return text
    upper = text.upper()
    for key in MENTORS:
        if key.upper() == upper:
            return key
    return DEFAULT_MENTOR


def get_mentor(value: Any) -> dict[str, Any]:
    """Devuelve la identidad completa del mentor (nunca falla)."""
    return MENTORS[mentor_key(value)]


def mentor_emoji(value: Any) -> str:
    return get_mentor(value)["emoji"]


def mentor_theme(value: Any) -> dict[str, Any]:
    """Datos listos para pintar la interfaz con la identidad del mentor."""
    mentor = get_mentor(value)
    return {
        "key": mentor["key"],
        "emoji": mentor["emoji"],
        "name": mentor["name"],
        "app_name": mentor["app_name"],
        "role": mentor["role"],
        "domain": mentor["domain"],
        "tagline": mentor["tagline"],
        "welcome": mentor["welcome"],
        "gradient": mentor["gradient"],
        "ring": mentor["ring"],
        "chip": mentor["chip"],
        "palette": mentor["palette"],
    }
