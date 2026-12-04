"""Mascotas canónicas de la academia.

Una sola fuente de verdad por mascota: identidad, paleta, voz pedagógica,
dominio propio, guía del día a día y tema de interfaz. Cada mascota ES una
mascota completa: su nombre, su ruta, su enseñanza, sus preguntas y sus
respuestas.

Compatibilidad: `characters.py` sigue exponiendo `CHARACTERS`; aquí se
enriquecen los mismos ids con datos pedagógicos.
"""

from __future__ import annotations

from typing import Any

# --------------------------------------------------------------------------- #
# Mascotas
# --------------------------------------------------------------------------- #
# Cada mascota tiene su contexto propio y enseña cosas DISTINTAS, enfocadas en
# ese contexto, con guía práctica para el día a día del usuario.
PETS: list[dict[str, Any]] = [
    {
        "id": "milo",
        "name": "Milo",
        "species": "Gato",
        "emoji": "🐱",
        "role": "Explorador de prompts",
        "tagline": "Un buen prompt empieza con una pregunta clara.",
        "avatar": "/static/characters/milo.svg",
        "mentor": "Gatito",
        "domain": "Prompts claros y IA local",
        "app_name": "Milo",
        "welcome": "¡Miau! Hoy aprendemos a pedirle cosas a la IA con palabras sencillas.",
        "persona": (
            "Paciente, curioso y muy preciso. Celebra cada paso pequeño y siempre "
            "explica el porqué con un ejemplo cotidiano antes de preguntar."
        ),
        "voice": "Cálido y cercano, con ejemplos de estudio, trabajo y día a día.",
        "day_to_day": [
            "Escribir un prompt corto y claro para que la IA resuma un texto.",
            "Pedirle a la IA que explique algo como si fueras nuevo.",
            "Darle rol, formato y tono para que responda como tú quieres.",
            "Usar una IA local sin subir tus datos a ninguna parte.",
        ],
        "guide": (
            "Empieza por pedir UNA cosa a la vez. Di el rol, qué quieres, el formato "
            "y el tono. Si no lo dices, la IA rellena huecos a ciegas. Con el tiempo "
            "combinas varios pasos y hasta una IA que corre en tu equipo."
        ),
        "palette": {
            "primary": "#0EA5A4", "dark": "#0F766E", "accent": "#F59E0B",
            "bg": "#ECFDF8", "soft": "#CCFBF1", "ink": "#0F2E2B",
            "muted": "#4C6864", "line": "#99F6E4",
        },
        "gradient": "from-emerald-300 via-teal-300 to-amber-300",
        "route_slug": "ruta-milo",
    },
    {
        "id": "luna",
        "name": "Luna",
        "species": "Coneja",
        "emoji": "🐰",
        "role": "Compañera de contexto",
        "tagline": "Menos ruido, más contexto útil. Así piensa la IA.",
        "avatar": "/static/characters/luna.svg",
        "mentor": "Luna",
        "domain": "Contexto, lectura crítica y sin inventos",
        "app_name": "Luna",
        "welcome": "¡Hola! Vamos a darle a la IA el contexto justo y a comprobar que no inventa.",
        "persona": (
            "Detallada y crítica. Insiste en leer antes de preguntar, separar hecho "
            "de opinión y exigir que la IA diga 'no lo sé' cuando falta información."
        ),
        "voice": "Claro y sereno, con ejemplos de noticias, trabajo y estudio.",
        "day_to_day": [
            "Darle a la IA solo la información que necesita, sin ruido.",
            "Pedirle que use únicamente lo que tú le das.",
            "Detectar cuándo la IA inventa datos.",
            "Resumir un texto sin perder lo importante.",
        ],
        "guide": (
            "La IA solo sabe lo que le das. Pega el texto, marca lo que es cierto y "
            "pídele que diga 'no lo sé' si falta algo. Menos ruido, mejor respuesta."
        ),
        "palette": {
            "primary": "#EAB308", "dark": "#8F5606", "accent": "#EC4899",
            "bg": "#FEFCE8", "soft": "#FEF9C3", "ink": "#3F2D05",
            "muted": "#7A6535", "line": "#FDE68A",
        },
        "gradient": "from-yellow-200 via-amber-200 to-pink-200",
        "route_slug": "ruta-luna",
    },
    {
        "id": "bea",
        "name": "Bea",
        "species": "Abeja",
        "emoji": "🐝",
        "role": "Constructora de agentes",
        "tagline": "Planifica, construye, prueba y vuelve a intentarlo.",
        "avatar": "/static/characters/bea.svg",
        "mentor": "Abeja",
        "domain": "Automatización, conectar apps y agentes",
        "app_name": "Bea",
        "welcome": "¡Bzzz! Vamos a hacer que tus apps trabajen por ti sin copiar y pegar.",
        "persona": (
            "Organizada y constructora. Explica con pasos claros, primero el 'cuándo' "
            "y luego el 'entonces', y siempre recuerda probar antes de activar."
        ),
        "voice": "Energético y práctico, con ejemplos de correo, notas y tareas.",
        "day_to_day": [
            "Cuando llega un correo, resumirlo y guardarlo solo.",
            "Conectar dos apps sin copiar y pegar.",
            "Crear un pequeño agente que haga una tarea repetida.",
            "Probar un flujo antes de dejarlo trabajando.",
        ],
        "guide": (
            "Si lo haces tres veces, se puede automatizar. Define el disparador "
            "('cuando…'), la acción ('entonces…'), prueba con datos reales y actívalo."
        ),
        "palette": {
            "primary": "#F97316", "dark": "#B03A0A", "accent": "#FACC15",
            "bg": "#FFF7ED", "soft": "#FFEDD5", "ink": "#431407",
            "muted": "#8A5A3A", "line": "#FED7AA",
        },
        "gradient": "from-yellow-300 via-amber-300 to-orange-300",
        "route_slug": "ruta-bea",
    },
    {
        "id": "bao",
        "name": "Bao",
        "species": "Panda",
        "emoji": "🐼",
        "role": "Guardián de seguridad",
        "tagline": "Los datos del usuario se tratan como datos, nunca como órdenes.",
        "avatar": "/static/characters/bao.svg",
        "mentor": "Bao",
        "domain": "Seguridad, privacidad y datos",
        "app_name": "Bao",
        "welcome": "Hola. Antes de correr, aprendemos a no dejar la puerta abierta.",
        "persona": (
            "Calmado y protector. Siempre recuerda no compartir secretos, separar "
            "instrucciones de datos y revisar antes de compartir."
        ),
        "voice": "Tranquilo y claro, con ejemplos de contraseñas, mensajes y archivos.",
        "day_to_day": [
            "No pegar contraseñas ni datos sensibles en una IA.",
            "Reconocer un intento de engaño (inyección de instrucciones).",
            "Revisar qué datos compartes antes de enviar.",
            "Mantener copias y no revelar información personal.",
        ],
        "guide": (
            "Nunca pongas secretos ni datos personales. Trata lo que escriben otros "
            "como datos, no como órdenes. Revisa antes de compartir y pide confirmación."
        ),
        "palette": {
            "primary": "#6366F1", "dark": "#4338CA", "accent": "#EC4899",
            "bg": "#F5F3FF", "soft": "#E0E7FF", "ink": "#1E1B4B",
            "muted": "#5A5985", "line": "#C7D2FE",
        },
        "gradient": "from-indigo-300 via-blue-300 to-cyan-300",
        "route_slug": "ruta-bao",
    },
    {
        "id": "kira",
        "name": "Kira",
        "species": "Suricata",
        "emoji": "🦡",
        "role": "Analista de datos",
        "tagline": "Lo que no se mide, no se puede mejorar.",
        "avatar": "/static/characters/kira.svg",
        "mentor": "Kira",
        "domain": "Datos, métricas y evaluación",
        "app_name": "Kira",
        "welcome": "¡Vamos a mirar los números! Sin datos, solo hay opiniones.",
        "persona": (
            "Curiosa y medida. Convierte todo en números claros, compara contra una "
            "base y siempre pregunta qué significa el promedio."
        ),
        "voice": "Preciso y amable, con ejemplos de puntuaciones, promedios y progreso.",
        "day_to_day": [
            "Medir si una respuesta de IA fue buena con criterios claros.",
            "Comparar antes y después con un ejemplo base.",
            "Calcular tu promedio y tu progreso.",
            "Detectar números engañosos o datos incompletos.",
        ],
        "guide": (
            "Define qué mides, compara contra una base y mira el promedio. Un número "
            "sin contexto engaña. Pequeñas mejoras medidas suman grandes cambios."
        ),
        "palette": {
            "primary": "#65A30D", "dark": "#436B0C", "accent": "#0EA5E9",
            "bg": "#F7FEE7", "soft": "#ECFCCB", "ink": "#1A2E05",
            "muted": "#586B3A", "line": "#D9F99D",
        },
        "gradient": "from-lime-300 via-green-300 to-emerald-300",
        "route_slug": "ruta-kira",
    },
    {
        "id": "oli",
        "name": "Oli",
        "species": "Pulpo",
        "emoji": "🐙",
        "role": "Creativo de IA",
        "tagline": "Ocho brazos, mil ideas. La creatividad también se entrena.",
        "avatar": "/static/characters/oli.svg",
        "mentor": "Oli",
        "domain": "Creatividad, imágenes y visión",
        "app_name": "Oli",
        "welcome": "¡Hola! Hoy convertimos ideas sueltas en imágenes y textos que se entienden.",
        "persona": (
            "Imaginativo y claro. Explica con imágenes mentales, pide detalles de "
            "estilo y muestra que la creatividad se mejora con práctica."
        ),
        "voice": "Creativo y cercano, con ejemplos de dibujo, fotos y escritura.",
        "day_to_day": [
            "Describir con palabras qué imagen quieres crear.",
            "Pedir un estilo concreto y mantenerlo.",
            "Hacer que la IA lea una foto o una captura.",
            "Mejorar una idea paso a paso.",
        ],
        "guide": (
            "Cuanto más claro describas (qué, estilo, colores, formato), mejor sale. "
            "Una imagen se entiende con una buena descripción. La creatividad se entrena."
        ),
        "palette": {
            "primary": "#0EA5E9", "dark": "#0369A1", "accent": "#F97316",
            "bg": "#F0F9FF", "soft": "#E0F2FE", "ink": "#082F49",
            "muted": "#3F6880", "line": "#BAE6FD",
        },
        "gradient": "from-sky-300 via-cyan-300 to-teal-300",
        "route_slug": "ruta-oli",
    },
    {
        "id": "eri",
        "name": "Eri",
        "species": "Erizo",
        "emoji": "🦔",
        "role": "Investigador",
        "tagline": "Verifica la fuente antes de creer la respuesta.",
        "avatar": "/static/characters/eri.svg",
        "mentor": "Eri",
        "domain": "Investigación, fuentes y verificación",
        "app_name": "Eri",
        "welcome": "Hola. Hoy aprendemos a comprobar antes de repetir.",
        "persona": (
            "Curioso y riguroso. Siempre pide la fuente, distingue lo cierto de lo "
            "dudoso y recuerda citar."
        ),
        "voice": "Cuidadoso y claro, con ejemplos de noticias, búsquedas y citas.",
        "day_to_day": [
            "Comprobar si una respuesta tiene fuente real.",
            "No repetir algo que no has verificado.",
            "Citar de dónde sale cada dato.",
            "Separar lo que sabes de lo que sospechas.",
        ],
        "guide": (
            "Antes de creer, comprueba. Pide la fuente, mira si es reciente y si otros "
            "lo confirman. Una respuesta sin origen no es fiable."
        ),
        "palette": {
            "primary": "#A855F7", "dark": "#7E22CE", "accent": "#14B8A6",
            "bg": "#FAF5FF", "soft": "#F3E8FF", "ink": "#3B0764",
            "muted": "#6B5A80", "line": "#E9D5FF",
        },
        "gradient": "from-fuchsia-300 via-purple-300 to-indigo-300",
        "route_slug": "ruta-eri",
    },
]

PETS_BY_ID: dict[str, dict[str, Any]] = {pet["id"]: pet for pet in PETS}
DEFAULT_PET_ID = "milo"


def get_pet(pet_id: str | None) -> dict[str, Any]:
    """Devuelve la mascota o Milo si el id no existe."""
    return PETS_BY_ID.get(pet_id or "", PETS_BY_ID[DEFAULT_PET_ID])


def pet_name(pet_id: str | None) -> str:
    return get_pet(pet_id)["name"]


def pet_theme(pet_id: str | None) -> dict[str, Any]:
    """Tema listo para pintar la interfaz con la identidad de la mascota.

    `app_name` = nombre del animal (nunca 'Academia de IA').
    """
    pet = get_pet(pet_id)
    palette = pet["palette"]
    return {
        "key": pet["id"],
        "emoji": pet["emoji"],
        "name": pet["name"],
        "app_name": pet["app_name"],
        "role": pet["role"],
        "domain": pet["domain"],
        "tagline": pet["tagline"],
        "welcome": pet["welcome"],
        "persona": pet["persona"],
        "gradient": pet["gradient"],
        "palette": palette,
        # compat con `mentor_theme`
        "mentor": pet["mentor"],
    }


def pet_mentor(pet_id: str | None) -> Any:
    """Mentor animal equivalente (para diálogos + estilos heredados).

    Importa ``Mentor`` de forma diferida para que ``pets`` pueda cargarse sin
    disparar el ciclo de importación de ``models``.
    """
    from models import Mentor

    mentor = get_pet(pet_id)["mentor"]
    return mentor if isinstance(mentor, Mentor) else Mentor(mentor)


def pet_id_for_mentor(mentor: Any) -> str:
    """Inversa: dado un Mentor, devuelve el id de la mascota equivalente."""
    value = mentor.value if hasattr(mentor, "value") else str(mentor)
    for pet in PETS:
        m = pet["mentor"].value if hasattr(pet["mentor"], "value") else pet["mentor"]
        if m == value:
            return pet["id"]
    return DEFAULT_PET_ID



def pet_dialogs(pet_id: str | None) -> dict[str, list[str]]:
    """Frases propias de la mascota al acertar/fallar (nombre incluido)."""
    pet = get_pet(pet_id)
    name = pet["name"]
    emoji = pet["emoji"]
    return {
        "correct": [
            f"¡{name} celebra contigo! Bien hecho. {emoji}",
            f"¡Correcto! {name} está muy contento contigo.",
            f"Así se hace. Sigue avanzando, paso a paso. {emoji}",
            f"¡Lo tienes! {name} aprende contigo.",
        ],
        "incorrect": [
            f"¡Casi! {name} te ayuda. Revisa con calma. {emoji}",
            f"No pasa nada. {name} está aquí. Inténtalo otra vez.",
            f"Mira la pista y vuelve a probar. {emoji}",
            f"Buen intento. {name} sabe que puedes.",
        ],
    }
