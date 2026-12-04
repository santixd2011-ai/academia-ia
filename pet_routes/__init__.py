"""Rutas propias de cada animalito.

Cada mascota tiene un módulo con sus 6 niveles (2 por etapa), su enseñanza y sus
retos. Este paquete solo expone los datos: no importa ``models`` ni ``pets``,
para que pueda cargarse sin ciclos. El ensamblado en unidades vive en
``pet_curriculum.py``.
"""

from __future__ import annotations

from typing import Any

from pet_routes import bao, bea, eri, kira, luna, milo, oli

STAGE_META: list[dict[str, str]] = [
    {
        "name": "Etapa 1 · Básico",
        "subtitle": "Cosas sencillas, paso a paso",
        "icon": "fa-seedling",
        "color": "emerald",
    },
    {
        "name": "Etapa 2 · Intermedio",
        "subtitle": "Combinar pasos con confianza",
        "icon": "fa-route",
        "color": "amber",
    },
    {
        "name": "Etapa 3 · Avanzado",
        "subtitle": "Flujos completos y buenos hábitos",
        "icon": "fa-rocket",
        "color": "violet",
    },
]

LESSONS_PER_STAGE = 2

ROUTES: dict[str, list[dict[str, Any]]] = {
    "milo": milo.LESSONS,
    "luna": luna.LESSONS,
    "bea": bea.LESSONS,
    "bao": bao.LESSONS,
    "kira": kira.LESSONS,
    "oli": oli.LESSONS,
    "eri": eri.LESSONS,
}
