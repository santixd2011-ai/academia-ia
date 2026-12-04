"""Constructores de retos y enseñanzas para las rutas de cada mascota.

Todo es dato serializable. ``correct_answer`` nunca se envía al cliente: el
servidor valida. Cada helper rellena las claves que el motor de juego
(``templates/challenge.html``) sabe pintar.

Este módulo NO importa ``models`` a propósito: así el paquete ``pet_routes``
puede importarse sin provocar un ciclo (``models`` → ``curriculum`` →
``pet_curriculum`` → ``pet_routes``). Los tipos de reto se escriben como sus
valores canónicos (``"multiple_choice"``…) y ``challenge_type`` los acepta.
"""

from __future__ import annotations

from typing import Any

# Recompensa estándar por reto (espejo de ``models.XP_PER_CHALLENGE``).
XP_REWARD = 10


def _content(
    instruction: str | None = None,
    terminal: str | None = None,
    code: str | None = None,
    example_prompt: str | None = None,
    **extra: Any,
) -> dict[str, Any]:
    content: dict[str, Any] = dict(extra)
    if instruction:
        content["instruction"] = instruction
    if terminal:
        content["terminal"] = terminal
    if code:
        content["code"] = code
    if example_prompt:
        content["example_prompt"] = example_prompt
    return content


def mc(
    prompt: str,
    options: list[str],
    correct: str,
    hint: str,
    explanation: str,
    difficulty: str = "Fácil",
    instruction: str | None = None,
    terminal: str | None = None,
    code: str | None = None,
    example_prompt: str | None = None,
) -> dict[str, Any]:
    return {
        "challenge_type": "multiple_choice",
        "difficulty": difficulty,
        "prompt": prompt,
        "content": _content(instruction or "Elige una sola respuesta.", terminal, code, example_prompt),
        "options": options,
        "correct_answer": correct,
        "hint": hint,
        "explanation": explanation,
        "xp_reward": XP_REWARD,
    }


def ms(
    prompt: str,
    options: list[str],
    correct: list[str],
    hint: str,
    explanation: str,
    difficulty: str = "Medio",
    instruction: str | None = None,
    terminal: str | None = None,
) -> dict[str, Any]:
    return {
        "challenge_type": "multi_select",
        "difficulty": difficulty,
        "prompt": prompt,
        "content": _content(instruction or "Marca TODAS las correctas. Puedes elegir varias.", terminal),
        "options": options,
        "correct_answer": correct,
        "hint": hint,
        "explanation": explanation,
        "xp_reward": XP_REWARD,
    }


def order(
    prompt: str,
    items: list[str],
    correct: list[str],
    hint: str,
    explanation: str,
    difficulty: str = "Medio",
    instruction: str | None = None,
    terminal: str | None = None,
) -> dict[str, Any]:
    return {
        "challenge_type": "drag_drop_order",
        "difficulty": difficulty,
        "prompt": prompt,
        "content": _content(
            instruction or "Toca las fichas en el orden correcto.",
            terminal,
            items=list(items),
            scrambled=list(items),
        ),
        "options": list(items),
        "correct_answer": list(correct),
        "hint": hint,
        "explanation": explanation,
        "xp_reward": XP_REWARD,
    }


def fill(
    prompt: str,
    template: str,
    blanks: list[str],
    bank: list[str],
    correct: dict[str, str],
    hint: str,
    explanation: str,
    difficulty: str = "Medio",
    instruction: str | None = None,
    terminal: str | None = None,
) -> dict[str, Any]:
    return {
        "challenge_type": "fill_blank",
        "difficulty": difficulty,
        "prompt": prompt,
        "content": _content(
            instruction or "Completa los huecos con las fichas.",
            terminal,
            template=template,
            blanks=[{"id": blank} for blank in blanks],
            bank=list(bank),
        ),
        "options": list(bank),
        "correct_answer": dict(correct),
        "hint": hint,
        "explanation": explanation,
        "xp_reward": XP_REWARD,
    }


def connect(
    prompt: str,
    left: list[str],
    right: list[str],
    correct: dict[str, str],
    hint: str,
    explanation: str,
    difficulty: str = "Medio",
    instruction: str | None = None,
) -> dict[str, Any]:
    return {
        "challenge_type": "connect_arrows",
        "difficulty": difficulty,
        "prompt": prompt,
        "content": _content(
            instruction or "Toca una pieza de la izquierda y luego su pareja.",
            left=[{"id": f"L{i}", "label": label} for i, label in enumerate(left, start=1)],
            right=[{"id": f"R{i}", "label": label} for i, label in enumerate(right, start=1)],
        ),
        "options": list(left) + list(right),
        "correct_answer": dict(correct),
        "hint": hint,
        "explanation": explanation,
        "xp_reward": XP_REWARD,
    }


def exact(
    prompt: str,
    options: list[str],
    correct: str,
    hint: str,
    explanation: str,
    difficulty: str = "Medio",
    instruction: str | None = None,
    terminal: str | None = None,
) -> dict[str, Any]:
    return {
        "challenge_type": "exact_param",
        "difficulty": difficulty,
        "prompt": prompt,
        "content": _content(instruction or "Escribe el parámetro exacto.", terminal),
        "options": list(options),
        "correct_answer": correct,
        "hint": hint,
        "explanation": explanation,
        "xp_reward": XP_REWARD,
    }


def teach(
    hook: str,
    concept: str,
    steps: list[str],
    example: str,
    terms: list[tuple[str, str]],
    mentor_line: str,
) -> dict[str, Any]:
    return {
        "hook": hook,
        "concept": concept,
        "steps": list(steps),
        "example": example,
        "terms": [{"term": term, "def": definition} for term, definition in terms],
        "mentor_line": mentor_line,
    }


def lesson(
    title: str,
    description: str,
    difficulty: str,
    teach_block: dict[str, Any],
    challenges: list[dict[str, Any]],
) -> dict[str, Any]:
    return {
        "title": title,
        "description": description,
        "difficulty": difficulty,
        "teach": teach_block,
        "challenges": challenges,
    }
