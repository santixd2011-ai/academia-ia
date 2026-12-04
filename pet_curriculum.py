"""Ruta de aprendizaje propia para cada mascota (ensamblado de unidades).

La fuente de verdad del contenido vive en el paquete ``pet_routes``: un módulo
por mascota con 6 niveles, su enseñanza y sus retos. Aquí se agrupan esos
niveles en 3 etapas (simple → avanzado) y se construye ``SEED_UNITS``.

Cada mascota tiene 3 etapas con 2 niveles cada una:

* Etapa 1 · Básico       — cosas sencillas, super sencillas.
* Etapa 2 · Intermedio   — combinar pasos con confianza.
* Etapa 3 · Avanzado     — flujos completos y buenos hábitos.

Cada nivel trae SIEMPRE un bloque ``teach`` (enseñamos ANTES de preguntar) y sus
retos. Todo es dato serializable; ``correct_answer`` nunca se envía al cliente.

Regla de oro: el título de cada nivel es único en toda la app, porque la siembra
busca lecciones por título (``main.seed_units_and_lessons``). Si dos mascotas
repiten título, se desambigua con el nombre de la mascota.
"""

from __future__ import annotations

from typing import Any

from pet_routes import LESSONS_PER_STAGE, ROUTES, STAGE_META
from pets import PETS


def _mentor_for(pet: dict[str, Any]) -> str:
    """Nombre canónico del mentor (``"Gatito"``…), aceptado por la columna Enum."""
    mentor = pet["mentor"]
    return mentor.value if hasattr(mentor, "value") else str(mentor)


def _unique_title(title: str, pet_name: str, used: set[str]) -> str:
    """Evita colisiones de título entre mascotas (la siembra busca por título)."""
    candidate = title
    if candidate in used:
        candidate = f"{title} · {pet_name}"
    suffix = 2
    while candidate in used:
        candidate = f"{title} · {pet_name} {suffix}"
        suffix += 1
    used.add(candidate)
    return candidate


def build_units() -> list[dict[str, Any]]:
    """Construye ``SEED_UNITS``: 3 etapas por mascota, 2 niveles por etapa."""
    units: list[dict[str, Any]] = []
    used_titles: set[str] = set()
    order = 0
    expected = len(STAGE_META) * LESSONS_PER_STAGE

    for pet in PETS:
        pet_id = pet["id"]
        lessons = ROUTES.get(pet_id) or []
        if len(lessons) != expected:
            raise ValueError(
                f"La ruta de {pet['name']} debe tener {expected} niveles, tiene {len(lessons)}."
            )

        mentor = _mentor_for(pet)
        level_number = 0

        for stage_index, meta in enumerate(STAGE_META):
            order += 1
            start = stage_index * LESSONS_PER_STAGE
            stage_lessons = lessons[start : start + LESSONS_PER_STAGE]
            lessons_out: list[dict[str, Any]] = []

            for lesson_seed in stage_lessons:
                level_number += 1
                lessons_out.append(
                    {
                        "level_number": level_number,
                        "guide_ref": f"Guía {level_number}",
                        "title": _unique_title(lesson_seed["title"], pet["name"], used_titles),
                        "description": lesson_seed["description"],
                        "type": "micro_reto",
                        "difficulty": lesson_seed.get("difficulty", "Fácil"),
                        "mentor": mentor,
                        "teach": lesson_seed["teach"],
                        "challenges": lesson_seed["challenges"],
                        "pet_id": pet_id,
                    }
                )

            units.append(
                {
                    "name": f"{meta['name']} · {pet['name']}",
                    "subtitle": meta["subtitle"],
                    "slug": f"{pet_id}-etapa-{stage_index + 1}",
                    "order_index": order,
                    "mentor": mentor,
                    "icon": meta["icon"],
                    "color": meta["color"],
                    "pet_id": pet_id,
                    "lessons": lessons_out,
                }
            )

    return units


def build_pet_units() -> list[dict[str, Any]]:
    """Alias histórico de ``build_units``."""
    return build_units()


SEED_UNITS: list[dict[str, Any]] = build_units()
SEED_UNIT_NAMES = {unit["name"] for unit in SEED_UNITS}
SEED_LESSON_TITLES = {lesson["title"] for unit in SEED_UNITS for lesson in unit["lessons"]}
