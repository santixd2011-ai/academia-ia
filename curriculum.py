"""Currículo progresivo por mascota.

Cada mascota tiene su propia ruta (3 etapas simples → avanzado, 6 niveles),
su enseñanza, sus preguntas y sus respuestas. La construcción vive en
``pet_curriculum.py``; aquí se reexporta para mantener compatibilidad con
``models.py`` y el resto del código.

Cada nivel trae siempre ``teach`` (se muestra ANTES de preguntar) y retos
ordenados. Todo es dato serializable; ``correct_answer`` nunca se envía al
cliente (se valida en el servidor).
"""

from __future__ import annotations

from models import ChallengeType, Mentor, XP_PER_CHALLENGE  # noqa: F401
from pet_curriculum import (  # noqa: F401
    SEED_LESSON_TITLES,
    SEED_UNIT_NAMES,
    SEED_UNITS,
    STAGE_META,
)
