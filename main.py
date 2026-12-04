"""Motor FastAPI de la Academia de IA — app móvil (MVP Fase 1)."""

import math
from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path

from typing import Any

from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
from sqlalchemy import func, inspect, select, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from characters import CHARACTERS, DEFAULT_CHARACTER_ID, CHARACTERS_BY_ID, get_character
from database import Base, SessionLocal, engine, get_db
from pets import (
    DEFAULT_PET_ID,
    PETS,
    PETS_BY_ID,
    get_pet,
    pet_dialogs,
    pet_id_for_mentor,
    pet_mentor,
    pet_name,
    pet_theme,
)
from mentors import MENTORS, get_mentor, mentor_emoji as _mentor_emoji, mentor_theme
from models import (
    HEART_REGEN_MINUTES,
    MAX_HEARTS,
    SEED_LESSON_TITLES,
    SEED_UNITS,
    XP_PER_CHALLENGE,
    Attempt,
    Challenge,
    ChallengeType,
    Lesson,
    Mentor,
    Unit,
    User,
    UserProgress,
)

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Academia", docs_url="/docs", redoc_url=None)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

# Primer uso: si todavía no hay usuario, se envía a registrarse.
@app.middleware("http")
async def require_registration(request: Request, call_next):
    path = request.url.path
    if (
        path.startswith("/static")
        or path in {"/register", "/api/register", "/docs", "/openapi.json", "/redoc"}
    ):
        return await call_next(request)

    db = SessionLocal()
    try:
        user = primary_user(db)
    finally:
        db.close()

    if user is None:
        if path.startswith("/api/"):
            return JSONResponse(
                status_code=401,
                content={
                    "status": "error",
                    "success": False,
                    "message": "Primero regístrate para empezar tu academia.",
                    "redirect": "/register",
                },
            )
        return RedirectResponse(url="/register", status_code=303)

    return await call_next(request)

# Primer uso: si todavía no hay usuario, se envía a registrarse.
@app.middleware("http")
async def require_registration(request: Request, call_next):
    path = request.url.path
    if (
        path.startswith("/static")
        or path in {"/register", "/api/register", "/docs", "/openapi.json", "/redoc"}
    ):
        return await call_next(request)

    db = SessionLocal()
    try:
        user = primary_user(db)
    finally:
        db.close()

    if user is None:
        if path.startswith("/api/"):
            return JSONResponse(
                status_code=401,
                content={
                    "status": "error",
                    "success": False,
                    "message": "Primero regístrate para empezar tu academia.",
                    "redirect": "/register",
                },
            )
        return RedirectResponse(url="/register", status_code=303)

    return await call_next(request)

XP_POR_LECCION = XP_PER_CHALLENGE
VIDAS_INICIALES = 5
DEMO_USERNAME = "Estudiante"
XP_POR_NIVEL = 30

# Retos de la Fase 1. Validación simulada pero determinista: longitud mínima
# y número de palabras clave del tema.
CHALLENGES = {
    "Prompting Básico": {
        "instruction": "Escribe un prompt para resumir un texto en 3 líneas, indicando rol, formato y tono.",
        "hint": "Menciona el rol, el formato de salida y el tono esperado.",
        "placeholder": "Ej: Actúa como editor y resume el siguiente texto en 3 líneas con tono neutral...",
        "keywords": ["resum", "texto", "rol", "formato", "tono", "líneas"],
        "min_keywords": 3,
        "min_length": 25,
    },
    "Ingeniería de Contexto": {
        "instruction": "Describe cómo dar contexto suficiente a un modelo sin saturar su ventana.",
        "hint": "Habla de seleccionar información relevante, ejemplos y recortar ruido.",
        "placeholder": "Ej: Selecciona solo los documentos relevantes, incluye 2 ejemplos y elimina...",
        "keywords": ["contexto", "relevante", "ejemplo", "ruido", "ventana", "recort"],
        "min_keywords": 3,
        "min_length": 25,
    },
    "RAG y Búsqueda Semántica": {
        "instruction": "Explica en tu propia respuesta qué pasos forman un pipeline RAG básico.",
        "hint": "Indexación, búsqueda de similitud, recuperación y generación con el contexto.",
        "placeholder": "Ej: Primero divido los documentos en fragmentos, genero embeddings y luego...",
        "keywords": ["embedding", "recuper", "busqued", "búsqued", "fragment", "gener", "similitud"],
        "min_keywords": 3,
        "min_length": 25,
    },
    "Evaluación de Modelos": {
        "instruction": "Propón cómo medir la calidad de un asistente con criterios repetibles.",
        "hint": "Define métricas, un conjunto de pruebas y comparación contra una línea base.",
        "placeholder": "Ej: Creo un set de 20 preguntas, defino una rúbrica y comparo...",
        "keywords": ["métrica", "metrica", "prueb", "rúbrica", "rubrica", "base", "evalu"],
        "min_keywords": 3,
        "min_length": 25,
    },
    "Agentes y Herramientas": {
        "instruction": "Diseña un agente simple que use una herramienta externa con seguridad.",
        "hint": "Menciona planificación, uso de herramientas, validación y límites.",
        "placeholder": "Ej: El agente planea, llama a la herramienta, valida el resultado y aplica límites...",
        "keywords": ["herramient", "plan", "valid", "límite", "limite", "segur", "agente"],
        "min_keywords": 3,
        "min_length": 25,
    },
    "Seguridad y Límites": {
        "instruction": "Explica cómo evitar una inyección de prompt y qué límites aplicar a un agente.",
        "hint": "Separa instrucciones de datos, valida salidas y define límites de gasto y acciones.",
        "placeholder": "Ej: Trato el texto del usuario como dato, valido la salida y limito las herramientas...",
        "keywords": ["inyec", "prompt", "valid", "límite", "limite", "segur", "dato"],
        "min_keywords": 3,
        "min_length": 25,
    },
    "Memoria y Estado": {
        "instruction": "Describe cómo mantener memoria a corto y largo plazo en un asistente.",
        "hint": "Contexto de la conversación, resumen, almacenamiento persistente y recuperación.",
        "placeholder": "Ej: Mantengo el contexto reciente en memoria y guardo un resumen persistente...",
        "keywords": ["memoria", "estado", "corto", "largo", "persist", "contexto", "resumen"],
        "min_keywords": 3,
        "min_length": 25,
    },
}

DEFAULT_CHALLENGE = {
    "instruction": "Escribe una respuesta técnica completa y argumentada sobre el tema de la lección.",
    "hint": "Incluye al menos tres conceptos clave de la lección.",
    "placeholder": "Escribe aquí tu respuesta...",
    "keywords": ["ia", "modelo", "datos", "prompt", "respuesta"],
    "min_keywords": 2,
    "min_length": 25,
}

UNITS = [
    {
        "name": "Fundamentos",
        "subtitle": "Prompting y contexto",
        "icon": "fa-seedling",
        "color": "blue",
        "types": ["Prompting Básico", "Ingeniería de Contexto"],
    },
    {
        "name": "Conocimiento aplicado",
        "subtitle": "RAG y evaluación",
        "icon": "fa-database",
        "color": "cyan",
        "types": ["RAG y Búsqueda Semántica", "Evaluación de Modelos"],
    },
    {
        "name": "Agentes avanzados",
        "subtitle": "Herramientas, seguridad y memoria",
        "icon": "fa-robot",
        "color": "violet",
        "types": ["Agentes y Herramientas", "Seguridad y Límites", "Memoria y Estado"],
    },
]

SEED_LESSONS = [
    {
        "title": "Prompting Básico",
        "description": "Aprende a dar instrucciones claras: rol, tarea, formato y restricciones.",
        "type": "Prompting Básico",
    },
    {
        "title": "Ingeniería de Contexto",
        "description": "Selecciona la información correcta para que el modelo responda mejor.",
        "type": "Ingeniería de Contexto",
    },
    {
        "title": "RAG y Búsqueda Semántica",
        "description": "Conecta un modelo con tus propios documentos mediante embeddings.",
        "type": "RAG y Búsqueda Semántica",
    },
    {
        "title": "Evaluación de Modelos",
        "description": "Mide la calidad de tus prompts con criterios repetibles.",
        "type": "Evaluación de Modelos",
    },
    {
        "title": "Agentes y Herramientas",
        "description": "Crea agentes que planifican, usan herramientas y respetan límites.",
        "type": "Agentes y Herramientas",
    },
    {
        "title": "Seguridad y Límites",
        "description": "Protege tu agente contra inyecciones y define barreras de acción.",
        "type": "Seguridad y Límites",
    },
    {
        "title": "Memoria y Estado",
        "description": "Diseña memoria a corto plazo y persistente para conversaciones largas.",
        "type": "Memoria y Estado",
    },
]

LEVEL_TITLES = [
    "Explorador", "Aprendiz", "Practicante", "Constructor", "Analista",
    "Arquitecto", "Maestro IA", "Leyenda",
]


def _utc_now() -> datetime:
    """UTC naive (SQLite no conserva tzinfo)."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


def ordered_lessons(db: Session, pet_id: str | None = None) -> list[Lesson]:
    """Niveles con estructura sembrada (`unit_id` no nulo), en orden.

    No borra nada; contenido heredado sin `unit_id` simplemente no entra en el
    orden/desbloqueio ni cuenta como nivel sembrado.

    Si se pasa `pet_id`, devuelve solo la ruta de esa mascota (cada animalito
    tiene su propia ruta).
    """
    stmt = (
        select(Lesson)
        .join(Unit, Lesson.unit_id == Unit.id)
        .where(Lesson.unit_id.isnot(None))
        .order_by(Unit.order_index, Lesson.order_index, Lesson.id)
    )
    if pet_id:
        stmt = stmt.where(Unit.pet_id == pet_id)
    return list(db.scalars(stmt).all())


def current_pet_id(user: User | None) -> str:
    """Mascota activa del usuario (`character`); por defecto Milo."""
    if user is None:
        return DEFAULT_PET_ID
    pet = (user.character or "").strip()
    return pet if pet in PETS_BY_ID else DEFAULT_PET_ID


def lesson_pet_id(lesson: Lesson | None) -> str:
    """Mascota dueña de un nivel.

    Se resuelve por la unidad sembrada (`Unit.pet_id`); si el nivel es heredado
    y no tiene unidad, se deduce de su mentor. Sirve para impedir que un usuario
    juegue retos de una ruta que no es la suya.
    """
    if lesson is None:
        return DEFAULT_PET_ID
    unit = lesson.unit
    if unit is not None and unit.pet_id:
        return unit.pet_id
    return pet_id_for_mentor(lesson.mentor)


def primary_user(db: Session) -> User | None:
    return db.scalars(select(User).order_by(User.id).limit(1)).first()


def completed_lesson_ids(db: Session, user_id: int) -> set[int]:
    rows = db.scalars(
        select(UserProgress.lesson_id).where(UserProgress.user_id == user_id)
    ).all()
    return set(rows)


def solved_challenge_ids(db: Session, user_id: int) -> set[int]:
    """Retos que el usuario ya acertó al menos una vez."""
    rows = db.scalars(
        select(Attempt.challenge_id).where(
            Attempt.user_id == user_id,
            Attempt.is_correct.is_(True),
            Attempt.challenge_id.is_not(None),
        )
    ).all()
    return {int(row) for row in rows if row is not None}


def first_unsolved_challenge(db: Session, user: User, lesson: Lesson | None) -> int | None:
    """Primer reto pendiente del nivel (o el primero si ya está completo)."""
    if lesson is None:
        return None
    challenges = ordered_challenges(lesson)
    if not challenges:
        return None
    solved = solved_challenge_ids(db, user.id)
    for challenge in challenges:
        if challenge.id not in solved:
            return challenge.id
    return challenges[0].id


def sync_lesson_locks(db: Session, user_id: int, pet_id: str | None = None) -> None:
    """Una lección se desbloquea cuando la anterior está completada.

    El desbloqueo es **por mascota**: cada animalito tiene su propia ruta y su
    propio progreso. Si se pasa `pet_id`, solo se recalcula esa ruta.
    """
    done = completed_lesson_ids(db, user_id)

    pet_ids = [pet_id] if pet_id else [p["id"] for p in PETS]
    changed = False
    for current_pet in pet_ids:
        previous_id: int | None = None
        for lesson in ordered_lessons(db, current_pet):
            should_be_locked = previous_id is not None and previous_id not in done
            if lesson.is_locked != should_be_locked:
                lesson.is_locked = should_be_locked
                changed = True
            previous_id = lesson.id

    if changed:
        db.commit()


def register_visit(db: Session, user: User) -> None:
    """Actualiza la racha: +1 si es día consecutivo, 1 si se rompió."""
    now = _utc_now()
    today = now.date()
    last = user.last_login.date() if user.last_login else None

    if last is None or last < today - timedelta(days=1):
        user.streak = 1
    elif last == today - timedelta(days=1):
        user.streak += 1

    user.last_login = now
    db.add(user)
    db.commit()


def ensure_user_schema() -> None:
    """Migra bases existentes sin perder XP ni progreso.

    Renombra columnas históricas a los nombres canónicos de gamificación
    (``lives``→``hearts``, ``xp``→``xp_points``, ``streak``→``streak_days``,
    ``last_login``→``last_login_date``) y añade ``active_mentor`` +
    ``last_heart_loss_at``. Conserva columnas del MVP (``character``...).
    """
    inspector = inspect(engine)
    if "users" not in inspector.get_table_names():
        return

    columns = {column["name"] for column in inspector.get_columns("users")}
    renames = {
        "lives": "hearts",
        "xp": "xp_points",
        "streak": "streak_days",
        "last_login": "last_login_date",
    }
    additions = {
        "character": "ALTER TABLE users ADD COLUMN character VARCHAR(20) NOT NULL DEFAULT 'milo'",
        "age_group": "ALTER TABLE users ADD COLUMN age_group VARCHAR(10) NOT NULL DEFAULT '12-14'",
        "daily_goal": "ALTER TABLE users ADD COLUMN daily_goal INTEGER NOT NULL DEFAULT 2",
        "onboarded": "ALTER TABLE users ADD COLUMN onboarded BOOLEAN NOT NULL DEFAULT 0",
        # canónicas de gamificación (no solo por renombre):
        "hearts": "ALTER TABLE users ADD COLUMN hearts INTEGER NOT NULL DEFAULT 5",
        "xp_points": "ALTER TABLE users ADD COLUMN xp_points INTEGER NOT NULL DEFAULT 0",
        "streak_days": "ALTER TABLE users ADD COLUMN streak_days INTEGER NOT NULL DEFAULT 0",
        "last_login_date": "ALTER TABLE users ADD COLUMN last_login_date DATETIME",
        "active_mentor": "ALTER TABLE users ADD COLUMN active_mentor VARCHAR(20) NOT NULL DEFAULT 'Gatito'",
        "last_heart_loss_at": "ALTER TABLE users ADD COLUMN last_heart_loss_at DATETIME",
    }

    with engine.begin() as connection:
        for old_name, new_name in renames.items():
            if old_name in columns and new_name not in columns:
                connection.execute(text(f"ALTER TABLE users RENAME COLUMN {old_name} TO {new_name}"))
                columns.discard(old_name)
                columns.add(new_name)
        for name, statement in additions.items():
            if name not in columns:
                connection.execute(text(statement))
                columns.add(name)
        # normaliza `active_mentor` a `Mentor.value` (no `NAME`): evita `LookupError`
        connection.execute(text(
            "UPDATE users SET active_mentor = CASE active_mentor "
            "WHEN 'GATITO' THEN 'Gatito' WHEN 'ABEJA' THEN 'Abeja' WHEN 'PULPO' THEN 'Pulpo' "
            "WHEN 'LUNA' THEN 'Luna' WHEN 'BAO' THEN 'Bao' WHEN 'KIRA' THEN 'Kira' "
            "WHEN 'OLI' THEN 'Oli' WHEN 'ERI' THEN 'Eri' ELSE active_mentor END"
        ))
        connection.execute(text(
            "UPDATE users SET active_mentor = 'Gatito' WHERE active_mentor IS NULL OR active_mentor NOT IN "
            "('Gatito','Abeja','Pulpo','Luna','Bao','Kira','Oli','Eri')"
        ))


def ensure_lesson_schema() -> None:
    """Añade columnas nuevas a ``lessons`` (mundos, guía, nivel, mentor)."""
    inspector = inspect(engine)
    if "lessons" not in inspector.get_table_names():
        return

    columns = {column["name"] for column in inspector.get_columns("lessons")}
    additions = {
        "unit_id": "ALTER TABLE lessons ADD COLUMN unit_id INTEGER",
        "guide_ref": "ALTER TABLE lessons ADD COLUMN guide_ref VARCHAR(60) NOT NULL DEFAULT ''",
        "level_number": "ALTER TABLE lessons ADD COLUMN level_number INTEGER NOT NULL DEFAULT 0",
        "difficulty": "ALTER TABLE lessons ADD COLUMN difficulty VARCHAR(20) NOT NULL DEFAULT 'Fácil'",
        "teach": "ALTER TABLE lessons ADD COLUMN teach JSON NOT NULL DEFAULT '{}'",
        "mentor": "ALTER TABLE lessons ADD COLUMN mentor VARCHAR(20) NOT NULL DEFAULT 'Gatito'",
    }
    with engine.begin() as connection:
        for name, statement in additions.items():
            if name not in columns:
                connection.execute(text(statement))
                columns.add(name)
        # normaliza `mentor` a `Mentor.value`
        connection.execute(text(
            "UPDATE lessons SET mentor = CASE mentor "
            "WHEN 'GATITO' THEN 'Gatito' WHEN 'ABEJA' THEN 'Abeja' WHEN 'PULPO' THEN 'Pulpo' "
            "WHEN 'LUNA' THEN 'Luna' WHEN 'BAO' THEN 'Bao' WHEN 'KIRA' THEN 'Kira' "
            "WHEN 'OLI' THEN 'Oli' WHEN 'ERI' THEN 'Eri' ELSE mentor END"
        ))
        connection.execute(text(
            "UPDATE lessons SET mentor = 'Gatito' WHERE mentor IS NULL OR mentor NOT IN "
            "('Gatito','Abeja','Pulpo','Luna','Bao','Kira','Oli','Eri')"
        ))


def ensure_unit_schema() -> None:
    """Añade ``units.pet_id`` (cada animalito tiene su propia ruta)."""
    inspector = inspect(engine)
    if "units" not in inspector.get_table_names():
        return

    columns = {column["name"] for column in inspector.get_columns("units")}
    if "pet_id" not in columns:
        with engine.begin() as connection:
            connection.execute(text("ALTER TABLE units ADD COLUMN pet_id VARCHAR(20)"))


def init_db() -> None:
    """Crea tablas, migra esquema y siembra 3 Mundos / 6 Niveles + Mentores."""
    Base.metadata.create_all(bind=engine)
    ensure_user_schema()
    ensure_lesson_schema()
    ensure_unit_schema()
    # `challenges`/`units` se crean con create_all; por si venimos de un MVP:
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        seed_units_and_lessons(db)
        db.commit()

        user = primary_user(db)
        if user is not None:
            sync_lesson_locks(db, user.id)


def seed_units_and_lessons(db: Session) -> None:
    """Siembra idempotente de ``SEED_UNITS`` (no duplica ni borra datos)."""
    existing_units = {unit.slug: unit for unit in db.scalars(select(Unit)).all()}

    for unit_seed in SEED_UNITS:
        unit = existing_units.get(unit_seed["slug"])
        if unit is None:
            unit = Unit(
                name=unit_seed["name"],
                subtitle=unit_seed.get("subtitle", ""),
                slug=unit_seed["slug"],
                order_index=unit_seed.get("order_index", 0),
                mentor=unit_seed["mentor"],
                icon=unit_seed.get("icon", "fa-star"),
                color=unit_seed.get("color", "blue"),
                pet_id=unit_seed.get("pet_id"),
            )
            db.add(unit)
            db.flush()
            existing_units[unit.slug] = unit
        else:
            unit.name = unit_seed["name"]
            unit.subtitle = unit_seed.get("subtitle", "")
            unit.order_index = unit_seed.get("order_index", 0)
            unit.mentor = unit_seed["mentor"]
            unit.icon = unit_seed.get("icon", unit.icon)
            unit.color = unit_seed.get("color", unit.color)
            unit.pet_id = unit_seed.get("pet_id") or unit.pet_id

        for lesson_seed in unit_seed["lessons"]:
            level_number = lesson_seed["level_number"]
            lesson = db.scalars(
                select(Lesson).where(Lesson.title == lesson_seed["title"])
            ).first()
            if lesson is None:
                lesson = Lesson(title=lesson_seed["title"])
                db.add(lesson)
            lesson.description = lesson_seed["description"]
            lesson.type = lesson_seed.get("type", "micro_reto")
            lesson.order_index = level_number
            lesson.level_number = level_number
            lesson.guide_ref = lesson_seed.get("guide_ref", "")
            lesson.difficulty = lesson_seed.get("difficulty", "Fácil")
            lesson.teach = lesson_seed.get("teach", {})
            lesson.mentor = lesson_seed.get("mentor", unit_seed["mentor"])
            lesson.unit_id = unit.id
            lesson.is_locked = level_number != 1
            db.flush()

            _seed_challenges(db, lesson, lesson_seed.get("challenges", []))

    # NO se poda ni se borra ninguna Lesson/UserProgress (no se pierde progreso).


def _prune_legacy_seeded_lessons(db: Session) -> None:
    """Retira sementes antiguas da própria app (sem `unit_id`).

    Não toca em conteúdo criado pelo utilizador. A ordem/desbloqueio
    (`order_index`, `sync_lesson_locks`) depende de uma única estrutura.
    """
    legacy = db.scalars(
        select(Lesson).where(Lesson.unit_id.is_(None), Lesson.title.notin_(SEED_LESSON_TITLES))
    ).all()
    # `_prune_legacy_seeded_lessons` eliminada: no se borra nada.
    return


def _seed_challenges(db: Session, lesson: Lesson, challenges: list[dict]) -> None:
    """Upsert idempotente por ``(lesson_id, order_index)``; no renumera ids."""
    existing = {c.order_index: c for c in list(lesson.challenges)}
    keep_orders: set[int] = set()

    for index, challenge_seed in enumerate(challenges, start=1):
        challenge = existing.get(index)
        if challenge is None:
            challenge = Challenge(lesson_id=lesson.id, order_index=index)
            db.add(challenge)
        challenge.order_index = index
        challenge.challenge_type = challenge_seed["challenge_type"]
        challenge.prompt = challenge_seed.get("prompt", "")
        challenge.content = challenge_seed.get("content", {})
        challenge.options = challenge_seed.get("options")
        challenge.correct_answer = challenge_seed.get("correct_answer")
        challenge.hint = challenge_seed.get("hint", "")
        challenge.explanation = challenge_seed.get("explanation", "")
        challenge.difficulty = challenge_seed.get("difficulty", "Fácil")
        challenge.xp_reward = challenge_seed.get("xp_reward", XP_PER_CHALLENGE)
        keep_orders.add(index)

    for order_index, challenge in existing.items():
        if order_index not in keep_orders:
            db.delete(challenge)
    db.flush()


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app.router.lifespan_context = lifespan


class AnswerPayload(BaseModel):
    """Respuesta a un micro-reto.

    Acepta `challenge_id` (nuevo) o `lesson_id` (heredado). `answer` es flexible:
    string, lista o mapping según `challenge_type`.
    """

    lesson_id: int | None = Field(default=None, gt=0)
    challenge_id: int | None = Field(default=None, gt=0)
    answer: Any = Field(default="")
    user_id: int | None = Field(default=None, gt=0)


class OnboardingPayload(BaseModel):
    character: str = Field(default=DEFAULT_CHARACTER_ID, max_length=20)
    age_group: str = Field(default="12-14", max_length=10)
    daily_goal: int = Field(default=2, ge=1, le=3)
    active_mentor: str | None = Field(default=None, max_length=20)
    edit: bool = False


class RegisterPayload(BaseModel):
    username: str = Field(..., min_length=2, max_length=24)


VALID_AGE_GROUPS = {"6-8", "9-11", "12-14", "15+"}


def needs_onboarding(user: User) -> bool:
    return not bool(user.onboarded)


def unit_for(lesson: Lesson) -> dict:
    """Unidad/Mundo de una lección: prefiere la relación DB `Unit`."""
    if lesson.unit is not None:
        unit = lesson.unit
        return {
            "name": unit.name,
            "subtitle": unit.subtitle,
            "icon": unit.icon,
            "color": unit.color,
            "slug": unit.slug,
            "order_index": unit.order_index,
            "mentor": unit.mentor.value if isinstance(unit.mentor, Mentor) else unit.mentor,
            "types": [],
        }
    for unit in UNITS:
        if lesson.type in unit["types"]:
            return unit
    return UNITS[0]


def build_units(lessons: list[Lesson], done: set[int], status_filter: str | None = None) -> list[dict]:
    """Agrupa lecciones por unidad para las vistas móviles."""
    result: list[dict] = []
    valid_filters = {"todos", "disponibles", "completados", "bloqueados"}
    active = status_filter if status_filter in valid_filters else "todos"

    # Orden de unidades: preserva `order_index`, sin duplicar.
    units_seen: list[dict] = []
    seen_names: set[str] = set()
    for lesson in lessons:
        unit = unit_for(lesson)
        if unit["name"] not in seen_names:
            seen_names.add(unit["name"])
            units_seen.append(unit)
    units_seen.sort(key=lambda u: u.get("order_index", 0))

    for unit in units_seen:
        items = []
        for lesson in lessons:
            if unit_for(lesson)["name"] != unit["name"]:
                continue

            is_done = lesson.id in done
            is_locked = lesson.is_locked and not is_done
            state = "completados" if is_done else ("bloqueados" if is_locked else "disponibles")

            if active != "todos" and state != active:
                continue

            items.append(
                {
                    "id": lesson.id,
                    "number": lesson.level_number or lesson.order_index,
                    "title": lesson.title,
                    "description": lesson.description,
                    "type": lesson.type,
                    "done": is_done,
                    "locked": is_locked,
                    "state": state,
                }
            )

        if items:
            result.append(
                {
                    "name": unit["name"],
                    "subtitle": unit.get("subtitle", ""),
                    "icon": unit.get("icon", "fa-star"),
                    "color": unit.get("color", "blue"),
                    "lessons": items,
                    "total": len([l for l in lessons if unit_for(l)["name"] == unit["name"]]),
                    "done": len([l for l in lessons if unit_for(l)["name"] == unit["name"] and l.id in done]),
                }
            )
    return result


def level_info(xp: int) -> dict:
    level = xp // XP_POR_NIVEL + 1
    return {
        "level": level,
        "title": LEVEL_TITLES[min(level - 1, len(LEVEL_TITLES) - 1)],
        "current_xp": xp % XP_POR_NIVEL,
        "needed_xp": XP_POR_NIVEL,
        "percent": round((xp % XP_POR_NIVEL) / XP_POR_NIVEL * 100),
    }


def completed_today(db: Session, user_id: int) -> int:
    """Cuenta las lecciones completadas hoy para la meta diaria."""
    rows = db.scalars(
        select(UserProgress.completed_at).where(UserProgress.user_id == user_id)
    ).all()
    today = _utc_now().date()
    return sum(1 for value in rows if value is not None and value.date() == today)


def learning_stats(db: Session, user: User, pet_id: str | None = None) -> dict[str, Any]:
    """Progreso, puntaje, precisión y promedios reales a partir de ``attempts``.

    Si se pasa `pet_id`, todo se calcula para la ruta de esa mascota. Cada
    animalito tiene su propio progreso y su propia media.
    """
    pet_id = pet_id or current_pet_id(user)
    lessons = ordered_lessons(db, pet_id)
    lesson_ids = {lesson.id for lesson in lessons}
    done_all = completed_lesson_ids(db, user.id)
    done = {lid for lid in done_all if lid in lesson_ids}

    attempts_all = db.scalars(select(Attempt).where(Attempt.user_id == user.id)).all()
    attempts = [a for a in attempts_all if a.lesson_id in lesson_ids]
    total_attempts = len(attempts)
    correct = sum(1 for attempt in attempts if attempt.is_correct)
    accuracy = round(correct / total_attempts * 100) if total_attempts else 0
    total_challenges = sum(len(ordered_challenges(lesson)) for lesson in lessons)
    progress = round(len(done) / len(lessons) * 100) if lessons else 0

    # puntuación por reto resuelto (promedio de XP por nivel completado)
    solved_challenges = {
        int(a.challenge_id) for a in attempts
        if a.is_correct and a.challenge_id is not None
    }
    total_xp = user.xp_points
    return {
        "pet_id": pet_id,
        "attempts": total_attempts,
        "correct": correct,
        "incorrect": total_attempts - correct,
        "accuracy": accuracy,                       # precisión (%)
        "score": correct,                           # puntaje: aciertos
        "progress_percent": progress,               # avance del mapa (%)
        "total_xp": total_xp,
        "avg_xp": round(total_xp / len(done), 1) if done else 0,   # media XP / nivel
        "avg_accuracy": accuracy,                   # media de precisión
        "solved_challenges": len(solved_challenges),
        "completed_count": len(done),
        "total_lessons": len(lessons),
        "total_challenges": total_challenges,
        "streak_days": user.streak_days,
        "hearts": user.hearts,
        "level_title": level_info(total_xp)["title"],
    }


def pet_route_summaries(db: Session, user: User) -> list[dict[str, Any]]:
    """Resumen de la ruta completa de cada animalito (3 etapas, 6 niveles).

    Cada mascota tiene su propia ruta y su propio progreso: aquí se calcula lo
    que el selector de rutas necesita mostrar sin tocar la ruta activa.
    """
    done_all = completed_lesson_ids(db, user.id)
    active_pet = current_pet_id(user)
    summaries: list[dict[str, Any]] = []

    for pet in PETS:
        pet_id = pet["id"]
        units = list(
            db.scalars(
                select(Unit).where(Unit.pet_id == pet_id).order_by(Unit.order_index)
            ).all()
        )
        stages: list[dict[str, Any]] = []
        total = 0
        done = 0

        for unit in units:
            unit_lessons = sorted(unit.lessons, key=lambda item: (item.order_index, item.id))
            unit_done = sum(1 for lesson in unit_lessons if lesson.id in done_all)
            total += len(unit_lessons)
            done += unit_done
            stages.append(
                {
                    "name": " · ".join(unit.name.split(" · ")[:2]),
                    "subtitle": unit.subtitle,
                    "icon": unit.icon,
                    "done": unit_done,
                    "total": len(unit_lessons),
                    "levels": [
                        {
                            "number": lesson.level_number or lesson.order_index,
                            "title": lesson.title,
                            "difficulty": lesson.difficulty,
                            "done": lesson.id in done_all,
                        }
                        for lesson in unit_lessons
                    ],
                }
            )

        summaries.append(
            {
                **pet,
                "stages": stages,
                "completed": done,
                "total_lessons": total,
                "progress_percent": round(done / total * 100) if total else 0,
                "is_active": pet_id == active_pet,
            }
        )

    return summaries


def page_context(user: User, active_tab: str, **extra) -> dict:
    """Contexto compartido: usuario, nivel, mascota activa y catálogo.

    El nombre de la app, la paleta, la voz y la ruta salen de la MASCOTA
    activa (`user.character`), nunca de una marca genérica.
    """
    pet_id = current_pet_id(user)
    pet = get_pet(pet_id)
    theme = pet_theme(pet_id)
    context = {
        "user": user,
        "level": level_info(user.xp_points),
        "character": pet,
        "characters": PETS,
        "pets": PETS,
        "pet": pet,
        "pet_id": pet_id,
        "active_tab": active_tab,
        "mentor_theme": theme,
        "mentor_emoji": theme["emoji"],
        "mentor_name": pet["name"],
        "app_name": pet["app_name"],
    }
    context.update(extra)
    return context


def render_page(request: Request, name: str, user: User, active_tab: str, **extra):
    return templates.TemplateResponse(
        request=request,
        name=name,
        context=page_context(user, active_tab, **extra),
    )


def evaluate_answer(lesson: Lesson | None, answer: str) -> tuple[bool, str]:
    """Validación simulada pero determinista del reto."""
    if lesson is None:
        return False, "No hay nivel asociado."
    challenge = CHALLENGES.get(lesson.type, DEFAULT_CHALLENGE)
    text = answer.strip().lower()

    if len(text) < challenge["min_length"]:
        return False, f"Tu respuesta es demasiado corta. Escribe al menos {challenge['min_length']} caracteres."

    matched = {word for word in challenge["keywords"] if word in text}
    if len(matched) < challenge["min_keywords"]:
        return False, f"Pista: {challenge['hint']}"

    return True, "¡Respuesta correcta!"


@app.get("/")
def dashboard(db: Session = Depends(get_db)):
    """La experiencia principal es el mapa del mentor activo."""
    return RedirectResponse(url="/map", status_code=302)


@app.get("/levels")
def levels_page(request: Request, status: str | None = None, db: Session = Depends(get_db)):
    user = primary_user(db)
    if user is None or needs_onboarding(user):
        return RedirectResponse(url="/onboarding", status_code=302)

    register_visit(db, user)
    refresh_hearts(user, db)
    pet_id = current_pet_id(user)
    lessons = ordered_lessons(db, pet_id)
    done = completed_lesson_ids(db, user.id)
    sync_lesson_locks(db, user.id, pet_id)
    lessons = ordered_lessons(db, pet_id)
    lesson_ids = {lesson.id for lesson in lessons}

    return render_page(
        request,
        "levels.html",
        user,
        "levels",
        units=build_units(lessons, done, status),
        active_filter=status or "todos",
        completed_count=len(done & lesson_ids),
        total_lessons=len(lessons),
        stats=learning_stats(db, user, pet_id),
    )


@app.get("/profile")
def profile_page(request: Request, db: Session = Depends(get_db)):
    user = primary_user(db)
    if user is None or needs_onboarding(user):
        return RedirectResponse(url="/onboarding", status_code=302)

    register_visit(db, user)
    refresh_hearts(user, db)
    pet_id = current_pet_id(user)
    lessons = ordered_lessons(db, pet_id)
    done = completed_lesson_ids(db, user.id)
    lesson_ids = {lesson.id for lesson in lessons}
    done_pet = done & lesson_ids
    total = len(lessons)
    completed = len(done_pet)

    achievements = [
        {"name": "Primer reto", "icon": "fa-flag-checkered", "unlocked": completed >= 1},
        {"name": "Racha de 3 días", "icon": "fa-fire", "unlocked": user.streak >= 3},
        {"name": "Media ruta", "icon": "fa-route", "unlocked": completed >= total / 2 if total else False},
        {"name": f"Maestro {pet_name(pet_id)}", "icon": "fa-graduation-cap", "unlocked": total > 0 and completed == total},
    ]

    return render_page(
        request,
        "profile.html",
        user,
        "profile",
        completed_count=completed,
        total_lessons=total,
        achievements=achievements,
        today_done=completed_today(db, user.id),
        stats=learning_stats(db, user, pet_id),
    )


@app.get("/lesson/{lesson_id}")
def lesson_view(lesson_id: int, request: Request, db: Session = Depends(get_db)):
    """Compatibilidad: los niveles son interactivos. Redirige al reto real.

    Antes `/lesson/{id}` mostraba una página de texto libre sin menús; ahora
    lleva al micro-reto interactivo `/challenge/{id}` para que responder
    siempre funcione.
    """
    user = primary_user(db)
    if user is None or needs_onboarding(user):
        return RedirectResponse(url="/onboarding", status_code=302)

    register_visit(db, user)
    refresh_hearts(user, db)
    lesson = db.get(Lesson, lesson_id)
    if lesson is None:
        return RedirectResponse(url="/", status_code=302)

    # Cada animalito tiene su ruta: no se puede saltar a la de otra mascota.
    if lesson_pet_id(lesson) != current_pet_id(user):
        return RedirectResponse(url="/map", status_code=302)

    challenges = ordered_challenges(lesson)
    if challenges:
        return RedirectResponse(url=f"/challenge/{challenges[0].id}", status_code=302)

    # Sin retos interactivos: página heredada de texto libre.
    challenge = CHALLENGES.get(lesson.type, DEFAULT_CHALLENGE)
    done = completed_lesson_ids(db, user.id)
    return render_page(
        request,
        "lesson.html",
        user,
        "home",
        lesson=lesson,
        challenge=challenge,
        locked=lesson.is_locked and lesson.id not in done,
        completed=lesson.id in done,
    )


@app.post("/api/validate_answer")
def validate_answer(payload: AnswerPayload, db: Session = Depends(get_db)):
    """Valida un micro-reto.

    * Resta 1 corazón (`hearts`) si la respuesta es incorrecta.
    * Incorrecta → ``{"status": "error", "hearts_left": X}`` (+ claves extra).
    * Correcta → ``{"status": "success", ...}`` y suma XP / completa nivel.
    * Si `hearts` llega a 0, el usuario no puede jugar hasta que pase tiempo
      (regeneración) o recargue (`/api/refill_hearts`, modal de recarga).
    """
    user = db.get(User, payload.user_id) if payload.user_id else primary_user(db)
    if user is None:
        return JSONResponse(
            status_code=503,
            content={"status": "error", "success": False, "message": "La base de datos aún no está inicializada."},
        )
    if needs_onboarding(user):
        return JSONResponse(
            status_code=403,
            content={"status": "error", "success": False, "message": "Elige tu personaje para empezar."},
        )

    # Regenera corazones por tiempo transcurrido antes de evaluar.
    refresh_hearts(user, db)

    challenge: Challenge | None = None
    lesson: Lesson | None = None

    if payload.challenge_id is not None:
        challenge = db.get(Challenge, payload.challenge_id)
        if challenge is None:
            return JSONResponse(
                status_code=404,
                content={"status": "error", "success": False, "message": "Reto no encontrado.", "hearts_left": user.hearts},
            )
        lesson = challenge.lesson
    elif payload.lesson_id is not None:
        lesson = db.get(Lesson, payload.lesson_id)
        if lesson is None:
            return JSONResponse(
                status_code=404,
                content={"status": "error", "success": False, "message": "Nivel no encontrado.", "hearts_left": user.hearts},
            )
        # `lesson_id` sin `challenge_id` = modo heredado texto-libre `evaluate_answer`.
        challenge = None

    if lesson is None:
        return JSONResponse(
            status_code=400,
            content={"status": "error", "success": False, "message": "Falta `challenge_id` o `lesson_id`.", "hearts_left": user.hearts},
        )

    # recalcula desbloqueo antes de comprobar `is_locked`
    pet_id = current_pet_id(user)

    # Solo se responde dentro de la ruta de la mascota activa.
    if lesson_pet_id(lesson) != pet_id:
        return JSONResponse(
            status_code=409,
            content={
                "status": "error",
                "success": False,
                "message": "Ese reto pertenece a otra ruta. Vuelve a tu mapa.",
                "hearts_left": user.hearts,
                "redirect": "/map",
            },
        )

    sync_lesson_locks(db, user.id, pet_id)
    done = completed_lesson_ids(db, user.id)
    if lesson.is_locked and lesson.id not in done:
        return JSONResponse(
            status_code=403,
            content={"status": "error", "success": False, "message": "Completa el nivel anterior para desbloquear este.", "hearts_left": user.hearts},
        )

    # Respuesta vacía / no enviada: NO es un intento incorrecto y NO gasta corazón.
    if answer_is_empty(payload.answer):
        return {
            "status": "error",
            "success": False,
            "reason": "empty_answer",
            "message": "Escribe o selecciona una respuesta antes de comprobar. No pierdes corazón.",
            "hearts_left": user.hearts,
            "lives": user.hearts,
            "xp_total": user.xp_points,
            "xp_ganado": 0,
            "can_play": user.hearts > 0,
            "challenge_id": payload.challenge_id,
            "lesson_id": lesson.id,
        }

    # Sin corazones no se puede jugar hasta recargar / pasar tiempo.
    if user.hearts <= 0:
        return {
            "status": "error",
            "success": False,
            "reason": "hearts_exhausted",
            "can_play": False,
            "message": "No te quedan corazones. Espera a recargar o usa el modal de recarga.",
            "hearts_left": 0,
            "lives": 0,
            "xp_total": user.xp_points,
            "seconds_until_next_heart": seconds_until_next_heart(user),
            "mentor_reaction": mentor_reaction(current_pet_id(user), correct=False, username=user.username),
        }

    if challenge is not None:
        is_correct, feedback = validate_challenge(challenge, payload.answer)
        xp_reward = challenge.xp_reward if challenge.xp_reward is not None else XP_PER_CHALLENGE
        challenge_id = challenge.id
    else:
        # Modo heredado del MVP: texto libre contra el reto por defecto del nivel.
        answer_text = answer_to_text(payload.answer)
        is_correct, feedback = evaluate_answer(lesson, answer_text)
        xp_reward = XP_POR_LECCION
        challenge_id = None

    # ¿Este reto ya se había resuelto antes? (se consulta ANTES de registrar el intento)
    if challenge is not None:
        already_solved = (
            db.scalar(
                select(func.count(Attempt.id)).where(
                    Attempt.user_id == user.id,
                    Attempt.challenge_id == challenge.id,
                    Attempt.is_correct.is_(True),
                )
            )
            or 0
        ) > 0
    else:
        already_solved = lesson.id in done

    # Registro de intentos: base de la precisión y los promedios reales.
    db.add(
        Attempt(
            user_id=user.id,
            lesson_id=lesson.id,
            challenge_id=(challenge.id if challenge is not None else None),
            is_correct=is_correct,
        )
    )

    if not is_correct:
        user.hearts = max(0, user.hearts - 1)
        # regla única de ancla: cada pérdida de corazón reinicia el reloj de regen
        user.last_heart_loss_at = _utc_now()
        try:
            db.commit()
        except SQLAlchemyError:
            db.rollback()
            raise
        return {
            # Especificación exacta:
            "status": "error",
            "hearts_left": user.hearts,
            # Claves adicionales (compatibilidad + UX):
            "success": False,
            "message": f"{feedback} Pierdes 1 corazón.",
            "feedback": feedback,
            "explanation": (challenge.explanation if challenge is not None else ""),
            "lives": user.hearts,
            "xp_total": user.xp_points,
            "xp_ganado": 0,
            "can_play": user.hearts > 0,
            "seconds_until_next_heart": seconds_until_next_heart(user),
            "challenge_id": challenge_id,
            "lesson_id": lesson.id,
            "mentor_reaction": mentor_reaction(current_pet_id(user), correct=False, username=user.username),
        }

    # ---- Respuesta correcta ----
    xp_ganado = 0
    if not already_solved:
        user.xp_points += xp_reward
        xp_ganado = xp_reward

    # El nivel se completa cuando TODOS sus retos tienen al menos un acierto.
    lesson_challenges = ordered_challenges(lesson)
    solved_ids = set(
        db.scalars(
            select(Attempt.challenge_id).where(
                Attempt.user_id == user.id,
                Attempt.lesson_id == lesson.id,
                Attempt.is_correct.is_(True),
            )
        ).all()
    )
    solved_ids.discard(None)
    if challenge is not None:
        solved_ids.add(challenge.id)
    lesson_completed = bool(lesson_challenges) and all(
        item.id in solved_ids for item in lesson_challenges
    )
    already_completed = lesson.id in done
    if lesson_completed and not already_completed:
        db.add(UserProgress(user_id=user.id, lesson_id=lesson.id))
    try:
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise

    sync_lesson_locks(db, user.id, pet_id)

    lessons = ordered_lessons(db, pet_id)
    next_lesson = next((item for item in lessons if item.order_index > lesson.order_index), None)
    next_challenge_id = None
    if challenge is not None:
        following = [
            c for c in ordered_challenges(lesson)
            if c.order_index > challenge.order_index
        ]
        next_challenge_id = following[0].id if following else None

    # Si el nivel termina, apunta al primer reto del siguiente nivel desbloqueado.
    next_lesson_challenge_id = None
    if next_challenge_id is None and next_lesson is not None:
        following_lesson = ordered_challenges(next_lesson)
        if following_lesson:
            next_lesson_challenge_id = following_lesson[0].id

    return {
        "status": "success",
        "success": True,
        "message": (
            f"¡Correcto! +{xp_ganado} XP."
            if xp_ganado
            else "¡Correcto! Este reto ya estaba resuelto, sin XP extra."
        ),
        "feedback": feedback,
        "explanation": (challenge.explanation if challenge is not None else ""),
        "xp_ganado": xp_ganado,
        "xp_total": user.xp_points,
        "xp_points": user.xp_points,
        "hearts_left": user.hearts,
        "lives": user.hearts,
        "can_play": user.hearts > 0,
        "challenge_id": challenge_id,
        "lesson_id": lesson.id,
        "next_challenge_id": next_challenge_id,
        "next_lesson_id": next_lesson.id if next_lesson else None,
        "next_lesson_challenge_id": next_lesson_challenge_id,
        "already_completed": already_completed,
        "lesson_completed": lesson_completed,
        "mentor_reaction": mentor_reaction(current_pet_id(user), correct=True, username=user.username),
    }


# --------------------------------------------------------------------------- #
# Validación de micro-retos
# --------------------------------------------------------------------------- #
def validate_challenge(challenge: Challenge, answer: Any) -> tuple[bool, str]:
    """Devuelve (is_correct, feedback) según `challenge_type`."""
    ctype = challenge.challenge_type
    correct = challenge.correct_answer

    if answer is None or answer == "" or answer == [] or answer == {}:
        return False, "Escribe o selecciona una respuesta antes de comprobar."

    if ctype == ChallengeType.DRAG_DROP_ORDER:
        got = [norm(x) for x in answer_to_list(answer)]
        want = [norm(x) for x in (correct or [])]
        ok = got == want and len(got) == len(want)
        return ok, ("¡Orden correcto!" if ok else "El orden no es correcto. Revisa la secuencia.")

    if ctype == ChallengeType.FILL_BLANK:
        got = answer_to_mapping(answer)
        want = {str(k): str(v) for k, v in (correct or {}).items()}
        ok = bool(want) and all(k in got and norm(got[k]) == norm(v) for k, v in want.items())
        return ok, ("¡Espacios completados!" if ok else "Revisa los espacios en blanco.")

    if ctype == ChallengeType.CONNECT_ARROWS:
        got = answer_to_mapping(answer)
        want = {str(k): str(v) for k, v in (correct or {}).items()}
        got_n = {norm(k): norm(v) for k, v in got.items()}
        want_n = {norm(k): norm(v) for k, v in want.items()}
        ok = bool(want_n) and got_n == want_n
        return ok, ("¡Conexiones correctas!" if ok else "Revisa las flechas: Trigger → Action.")

    if ctype == ChallengeType.IDENTIFY_ERROR:
        ok = answer_matches(answer, correct)
        return ok, ("¡Encontraste el error!" if ok else "Aún no. Revisa la línea que falta.")

    if ctype == ChallengeType.EXACT_PARAM:
        ok = answer_matches(answer, correct, exact=True)
        return ok, ("¡Parámetro exacto!" if ok else "No es el parámetro. Piensa en `--cref`.")

    if ctype == ChallengeType.MULTIPLE_CHOICE:
        ok = answer_matches(answer, correct)
        return ok, ("¡Correcto!" if ok else "Esa opción no es la correcta.")

    if ctype == ChallengeType.MULTI_SELECT:
        got = {norm(x) for x in answer_to_list(answer)}
        want = {norm(x) for x in (correct or [])}
        ok = bool(want) and got == want
        if ok:
            return True, "¡Selección completa!"
        if got and got < want:
            return False, "Falta alguna opción correcta por marcar."
        if got and want < got:
            return False, "Has marcado una opción que no corresponde."
        return False, "Revisa la selección: deben ser exactamente las opciones correctas."

    if ctype == ChallengeType.FREE_TEXT:
        # texto libre heredado: keyword matching del MVP contra el nivel
        ok, _fb = evaluate_answer(challenge.lesson, answer_to_text(answer))
        return ok, ("¡Respuesta correcta!" if ok else "Revisa tu respuesta.")

    # cualquier otro tipo: comparación contra `correct_answer`.
    ok = answer_matches(answer, correct)
    return ok, ("¡Respuesta correcta!" if ok else "Revisa tu respuesta.")


def norm(value: Any) -> str:
    """None → '' ; cadena vacía no se confunde con el string 'none'."""
    if value is None:
        return ""
    return " ".join(str(value).strip().lower().split())


def answer_to_text(answer: Any) -> str:
    if answer is None:
        return ""
    if isinstance(answer, str):
        return answer
    if isinstance(answer, (list, tuple)):
        return " ".join(str(x) for x in answer)
    if isinstance(answer, dict):
        return " ".join(f"{k} {v}" for k, v in answer.items())
    return str(answer)


def answer_to_list(answer: Any) -> list[str]:
    if isinstance(answer, (list, tuple)):
        return [str(x) for x in answer]
    if isinstance(answer, str):
        return [answer]
    return [str(answer)]


def answer_to_mapping(answer: Any) -> dict[str, str]:
    if isinstance(answer, dict):
        return {str(k): str(v) for k, v in answer.items()}
    return {}


def answer_matches(answer: Any, correct: Any, exact: bool = False) -> bool:
    """Compara respuesta vs correcta. `exact=True` (p. ej. EXACT_PARAM): sin normalizar."""
    if exact:
        atext = answer_to_text(answer).strip()
        ctext = (str(correct) if not isinstance(correct, list) else None)
        if isinstance(correct, list):
            return any(atext == str(c).strip() for c in correct)
        return atext == (ctext or "").strip()
    if isinstance(correct, list):
        return norm(answer_to_text(answer)) in {norm(c) for c in correct}
    return norm(answer_to_text(answer)) == norm(correct)


def answer_is_empty(answer: Any) -> bool:
    """True si no hay respuesta / vacía / mapping vacío (no es intento incorrecto)."""
    if answer is None:
        return True
    if isinstance(answer, str):
        return answer.strip() == ""
    if isinstance(answer, (list, tuple, set)):
        return len(answer) == 0
    if isinstance(answer, dict):
        return len(answer) == 0 or all(str(v).strip() == "" for v in answer.values())
    return False


def ordered_challenges(lesson: Lesson) -> list[Challenge]:
    return sorted(lesson.challenges, key=lambda c: c.order_index)


# --------------------------------------------------------------------------- #
# Corazones: regeneración por tiempo + recarga
# --------------------------------------------------------------------------- #
def refresh_hearts(user: User, db: Session) -> None:
    """Regenera corazones con el tiempo transcurrido (+1 cada HEART_REGEN_MINUTES)."""
    if user.hearts >= MAX_HEARTS:
        if user.last_heart_loss_at is not None:
            user.last_heart_loss_at = None
            db.commit()
        return
    if user.last_heart_loss_at is None:
        return

    now = _utc_now()
    elapsed = (now - user.last_heart_loss_at).total_seconds()
    period = HEART_REGEN_MINUTES * 60
    gained = int(elapsed // period)
    if gained <= 0:
        return

    user.hearts = min(MAX_HEARTS, user.hearts + gained)
    user.last_heart_loss_at = user.last_heart_loss_at + timedelta(minutes=HEART_REGEN_MINUTES * gained)
    if user.hearts >= MAX_HEARTS:
        user.last_heart_loss_at = None
    db.commit()


def seconds_until_next_heart(user: User) -> int:
    """Segundos restantes para regenerar el próximo corazón (0 si no aplica)."""
    if user.hearts >= MAX_HEARTS or user.last_heart_loss_at is None:
        return 0
    period = HEART_REGEN_MINUTES * 60
    elapsed = (_utc_now() - user.last_heart_loss_at).total_seconds()
    remainder = elapsed % period
    secs = period - remainder if remainder > 0 else period
    # `ceil` sin off-by-one (no trunca 899.99 a 899)
    return max(0, int(math.ceil(secs)))


@app.get("/api/hearts")
def hearts_status(db: Session = Depends(get_db)):
    user = primary_user(db)
    if user is None:
        return JSONResponse(status_code=503, content={"status": "error", "message": "Sin usuario."})
    refresh_hearts(user, db)
    return {
        "status": "success",
        "hearts_left": user.hearts,
        "max_hearts": MAX_HEARTS,
        "can_play": user.hearts > 0,
        "seconds_until_next_heart": seconds_until_next_heart(user),
        "regen_minutes": HEART_REGEN_MINUTES,
    }


@app.post("/api/refill_hearts")
def refill_hearts(db: Session = Depends(get_db)):
    """Modal de recarga: rellena los corazones al máximo y devuelve el estado."""
    user = primary_user(db)
    if user is None:
        return JSONResponse(status_code=503, content={"status": "error", "message": "Sin usuario."})

    refresh_hearts(user, db)
    user.hearts = MAX_HEARTS
    user.last_heart_loss_at = None
    db.commit()
    db.refresh(user)

    return {
        "status": "success",
        "refilled": True,
        "hearts_left": user.hearts,
        "max_hearts": MAX_HEARTS,
        "can_play": True,
        "seconds_until_next_heart": 0,
        "regen_minutes": HEART_REGEN_MINUTES,
        "mentor_reaction": mentor_reaction(current_pet_id(user), correct=True, username=user.username),
    }


# --------------------------------------------------------------------------- #
# Mentor dinámico
# --------------------------------------------------------------------------- #
MENTOR_DIALOGS: dict[str, dict[str, list[str]]] = {
    "Gatito": {
        "correct": [
            "¡Miau-velous! {username}, esa sintaxis está perfecta. 🐾",
            "Gatito ronronea: ¡Casi siempre revisa el prompt! Sigue así.",
            "¡Acertaste! Tu código huele a fresco.",
            "Gatito maúlla de alegría. +XP para ti.",
        ],
        "incorrect": [
            "¡Casi! Revisa la sintaxis del prompt, {username}. 🐾",
            "Gatito sacude la cola: no pasa nada, inténtalo otra vez.",
            "Miau... Casi. ¿Releíste el comando con calma?",
            "No te rindas. Gatito te ayuda: mira la pista.",
        ],
    },
    "Abeja": {
        "correct": [
            "¡Zumbido de éxito! Tu flujo está conectado. 🐝",
            "Abeja poliniza tu progreso: ¡Trigger → Action perfecto!",
            "¡Correcto! El escenario se ejecuta sin errores.",
            "Abeja celebra en el panal. ¡Sigue construyendo!",
        ],
        "incorrect": [
            "¡Casi! Revisa qué Trigger dispara qué Action. 🐝",
            "Abeja parpadea: hay un nodo suelto. ¿Lo conectaste?",
            "No pasa nada. Revisa la línea que falta en tu agente.",
            "Zzz... casi. Relee el código con atención.",
        ],
    },
    "Pulpo": {
        "correct": [
            "¡Ocho brazos de aplauso! Visión perfecta. 🐙",
            "Pulpo resplandece: ¡sacaste los datos de la imagen!",
            "¡Correcto! Mantienes la dirección de arte.",
            "Pulpo cambia al modo celebración. ¡Sigue!",
        ],
        "incorrect": [
            "¡Casi! ¿Es `--cref` o `--sref`? Mira bien. 🐙",
            "Pulpo gira sus brazos: aún no. Revisa el parámetro.",
            "Hmm. ¿El modelo lee imágenes o solo texto?",
            "No pasa nada. Pulpo te da una pista visual.",
        ],
    },
}
# Mentores extra reutilizan el tono de Gatito.
for _extra in ("Luna", "Bao", "Kira", "Oli", "Eri"):
    MENTOR_DIALOGS.setdefault(_extra, MENTOR_DIALOGS["Gatito"])

MENTOR_MOODS = {"correct": "celebrando", "incorrect": "animando"}


def mentor_value(mentor: Mentor | str) -> str:
    if isinstance(mentor, Mentor):
        return mentor.value
    text_value = str(mentor)
    # acepta tanto el NAME ('GATITO') como el value ('Gatito')
    try:
        return Mentor(text_value).value
    except ValueError:
        pass
    try:
        return Mentor[text_value].value
    except KeyError:
        return text_value


def mentor_emoji(mentor: Mentor | str) -> str:
    """Emoji del mentor, delegando en la identidad central (`mentors.py`)."""
    return _mentor_emoji(mentor)


def mentor_reaction(
    mentor: Mentor | str,
    correct: bool,
    username: str | None = None,
    context: str | None = None,
) -> dict[str, str]:
    """Devuelve un diálogo dinámico del animal según acierto/fallo."""
    import random

    # Resuelve la mascota: acepta id de mascota o Mentor.
    raw = mentor.value if isinstance(mentor, Mentor) else str(mentor)
    raw = mentor_value(mentor)
    if raw in PETS_BY_ID:
        pet_id = raw
    else:
        pet_id = pet_id_for_mentor(raw)
    name = pet_name(pet_id)
    # Diálogos propios de cada animalito; respaldo al tono genérico.
    pools = pet_dialogs(pet_id) or MENTOR_DIALOGS.get(name, MENTOR_DIALOGS["Gatito"])
    key = "correct" if correct else "incorrect"
    template = random.choice(pools[key])
    message = template.replace("{username}", username or "campeón")
    if context:
        message = f"{message} ({context})"
    return {
        "mentor": name,
        "pet": pet_id,
        "mood": MENTOR_MOODS[key],
        "state": key,
        "message": message,
        "dialog": message,  # alias
    }


class MentorReactionPayload(BaseModel):
    correct: bool
    mentor: str | None = None
    username: str | None = None
    context: str | None = None


@app.post("/api/mentor_reaction")
def mentor_reaction_endpoint(payload: MentorReactionPayload, db: Session = Depends(get_db)):
    """Diálogo dinámico del animalito según si el usuario falló o acertó."""
    user = primary_user(db)
    mentor = payload.mentor
    if mentor is None:
        mentor = current_pet_id(user) if user is not None else DEFAULT_PET_ID
    username = payload.username or (user.username if user is not None else None)
    return mentor_reaction(mentor, correct=payload.correct, username=username, context=payload.context)


class MentorPayload(BaseModel):
    mentor: str = Field(min_length=1, max_length=20)


@app.post("/api/set_mentor")
def set_mentor(payload: MentorPayload, db: Session = Depends(get_db)):
    """Fija la mascota activa. Cada animalito tiene su propia ruta."""
    user = primary_user(db)
    if user is None:
        return JSONResponse(status_code=503, content={"status": "error", "message": "Sin usuario."})

    raw = payload.mentor
    # Acepta id de mascota (milo, luna, ...) o nombre de Mentor (Gatito, ...).
    if raw in PETS_BY_ID:
        pet_id = raw
    else:
        pet_id = pet_id_for_mentor(mentor_value(raw))
    pet_id = pet_id if pet_id in PETS_BY_ID else DEFAULT_PET_ID

    user.character = pet_id
    user.active_mentor = pet_mentor(pet_id)
    try:
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
    sync_lesson_locks(db, user.id, pet_id)
    return {"status": "success", "pet_id": pet_id, "active_mentor": mentor_dict(pet_id)}


# --------------------------------------------------------------------------- #
# Página del Mapa de Ruta (Jinja2)
# --------------------------------------------------------------------------- #
@app.get("/map")
def map_page(request: Request, db: Session = Depends(get_db)):
    user = primary_user(db)
    if user is None or needs_onboarding(user):
        return RedirectResponse(url="/onboarding", status_code=302)

    pet_id = current_pet_id(user)
    pet = get_pet(pet_id)
    theme = pet_theme(pet_id)
    data = api_map(db)
    welcome = mentor_reaction(pet_id, correct=True, username=user.username)
    stats = learning_stats(db, user, pet_id)
    return templates.TemplateResponse(
        request=request,
        name="map.html",
        context={
            "user": user,
            "character": pet,
            "pet": pet,
            "pet_id": pet_id,
            "app_name": pet["app_name"],
            "level": level_info(user.xp_points),
            "units": data["units"],
            "mentor": mentor_dict(pet_id),
            "mentor_theme": theme,
            "mentor_emoji": pet["emoji"],
            "mentor_reaction": welcome,
            "stats": stats,
            "current_lesson_id": data["current_lesson_id"],
            "current_challenge_id": data["current_challenge_id"],
            "completed_count": data["completed_count"],
            "total_lessons": data["total_lessons"],
            "can_play": data["can_play"],
            "max_hearts": MAX_HEARTS,
            "active_tab": "home",
        },
    )


# --------------------------------------------------------------------------- #
# Carga del mapa y de retos (JSON)
# --------------------------------------------------------------------------- #
def mentor_dict(mentor: Mentor | str | None) -> dict[str, str]:
    """Identidad del animalito: nombre propio, nunca marca genérica."""
    raw = mentor.value if isinstance(mentor, Mentor) else (mentor or "")
    pet_id = raw if raw in PETS_BY_ID else pet_id_for_mentor(raw)
    pet = get_pet(pet_id)
    return {"id": pet["id"], "name": pet["name"], "species": pet["species"], "emoji": pet["emoji"]}


def unit_dict(unit: Unit) -> dict[str, Any]:
    pet_id = unit.pet_id or pet_id_for_mentor(unit.mentor.value if isinstance(unit.mentor, Mentor) else unit.mentor)
    pet = get_pet(pet_id)
    return {
        "id": unit.id,
        "name": unit.name,
        "subtitle": unit.subtitle,
        "slug": unit.slug,
        "order_index": unit.order_index,
        "mentor": mentor_dict(pet_id),
        "pet_id": pet_id,
        "pet_name": pet["name"],
        "pet_emoji": pet["emoji"],
        "app_name": pet["app_name"],
        "icon": unit.icon,
        "color": unit.color,
    }


def challenge_dict(challenge: Challenge) -> dict[str, Any]:
    return {
        "id": challenge.id,
        "lesson_id": challenge.lesson_id,
        "order_index": challenge.order_index,
        "challenge_type": challenge.challenge_type.value,
        "prompt": challenge.prompt,
        "content": challenge.content,
        "options": challenge.options,
        "hint": challenge.hint,
        "difficulty": challenge.difficulty,
        # `correct_answer` NO se expone en la carga del reto (se valida en servidor).
        "xp_reward": challenge.xp_reward,
    }


# `challenge_solution_dict` eliminada: `correct_answer` NUNCA se expone al cliente.


@app.get("/api/map")
def api_map(db: Session = Depends(get_db)):
    """Carga el mapa de la mascota activa: sus unidades, niveles y progreso."""
    user = primary_user(db)
    if user is None:
        return JSONResponse(status_code=503, content={"status": "error", "message": "Sin usuario."})

    pet_id = current_pet_id(user)
    refresh_hearts(user, db)
    units = list(
        db.scalars(
            select(Unit).where(Unit.pet_id == pet_id).order_by(Unit.order_index)
        ).all()
    )
    lessons = ordered_lessons(db, pet_id)
    done = completed_lesson_ids(db, user.id)
    sync_lesson_locks(db, user.id, pet_id)
    lessons = ordered_lessons(db, pet_id)

    units_payload: list[dict[str, Any]] = []
    for unit in units:
        unit_lessons = [lesson for lesson in lessons if lesson.unit_id == unit.id]
        unit_done = sum(1 for lesson in unit_lessons if lesson.id in done)
        units_payload.append(
            {
                **unit_dict(unit),
                "lessons": [
                    lesson_dict(lesson, done, user) for lesson in unit_lessons
                ],
                "total": len(unit_lessons),
                "done": unit_done,
                "progress_percent": round(unit_done / len(unit_lessons) * 100) if unit_lessons else 0,
            }
        )

    current = next((lesson for lesson in lessons if lesson.id not in done and not lesson.is_locked), None)
    if current is None:
        current = next((lesson for lesson in lessons if lesson.id not in done), lessons[0] if lessons else None)

    return {
        "status": "success",
        "user": user_dict(user),
        "pet_id": pet_id,
        "pet_name": pet_name(pet_id),
        "mentor": mentor_dict(pet_id),
        "mentor_reaction": mentor_reaction(pet_id, correct=True, username=user.username),
        "units": units_payload,
        "current_lesson_id": current.id if current else None,
        "current_challenge_id": (ordered_challenges(current)[0].id if current and ordered_challenges(current) else None),
        "completed_count": len(done & {lesson.id for lesson in lessons}),
        "total_lessons": len(lessons),
        "can_play": user.hearts > 0,
        "stats": learning_stats(db, user, pet_id),
    }


def lesson_dict(lesson: Lesson, done: set[int], user: User) -> dict[str, Any]:
    is_done = lesson.id in done
    locked = lesson.is_locked and not is_done
    challenges = ordered_challenges(lesson)
    return {
        "id": lesson.id,
        "level_number": lesson.level_number or lesson.order_index,
        "order_index": lesson.order_index,
        "title": lesson.title,
        "description": lesson.description,
        "type": lesson.type,
        "guide_ref": lesson.guide_ref,
        "difficulty": lesson.difficulty,
        "unit_id": lesson.unit_id,
        "mentor": mentor_dict(lesson.mentor),
        "done": is_done,
        "locked": locked,
        "state": "completados" if is_done else ("bloqueados" if locked else "disponibles"),
        "challenge_count": len(challenges),
        "first_challenge_id": challenges[0].id if challenges else None,
    }


def user_dict(user: User) -> dict[str, Any]:
    return {
        "id": user.id,
        "username": user.username,
        "hearts": user.hearts,
        "hearts_left": user.hearts,
        "max_hearts": MAX_HEARTS,
        "streak_days": user.streak_days,
        "streak": user.streak_days,
        "xp_points": user.xp_points,
        "xp": user.xp_points,
        "last_login_date": user.last_login_date.isoformat() if user.last_login_date else None,
        "active_mentor": mentor_dict(current_pet_id(user)),
        "character": user.character,
        "can_play": user.hearts > 0,
        "seconds_until_next_heart": seconds_until_next_heart(user),
    }


def challenge_view_context(db: Session, user: User, challenge: Challenge) -> dict[str, Any]:
    """Contexto compartido por la página del reto y su fragmento navegable.

    La mascota mostrada y el tema son los de la MASCOTA ACTIVA del usuario;
    cada animalito enseña su propia ruta.
    """
    lesson = challenge.lesson
    siblings = ordered_challenges(lesson)
    total = len(siblings) or 1
    index = next((i for i, c in enumerate(siblings) if c.id == challenge.id), 0)
    pet_id = current_pet_id(user)
    pet = get_pet(pet_id)
    theme = pet_theme(pet_id)
    return {
        "user": user,
        "challenge": challenge,
        "lesson": lesson,
        "mentor": {"id": pet["id"], "name": pet["name"], "species": pet["species"], "emoji": pet["emoji"]},
        "mentor_theme": theme,
        "mt": theme,
        "mentor_emoji": pet["emoji"],
        "pet": pet,
        "pet_id": pet_id,
        "app_name": pet["app_name"],
        "challenge_type": challenge.challenge_type.value,
        "challenge_index": index + 1,
        "challenge_count": total,
        # Enseñamos SIEMPRE antes de preguntar: bloque propio + primer reto.
        "show_teach": index == 0 and bool(lesson.teach),
        "progress_percent": round(index / total * 100),
        "max_hearts": MAX_HEARTS,
        "can_play": user.hearts > 0,
        "stats": learning_stats(db, user, pet_id),
    }


def challenge_payload(context: dict[str, Any]) -> dict[str, Any]:
    """Datos seguros del reto (nunca incluye la respuesta correcta)."""
    challenge: Challenge = context["challenge"]
    lesson: Lesson = context["lesson"]
    return {
        "id": challenge.id,
        "challenge_type": context["challenge_type"],
        "difficulty": challenge.difficulty,
        "content": challenge.content or {},
        "options": challenge.options or [],
        "lesson_id": lesson.id,
        "lesson_title": lesson.title,
        "has_teach": bool(context["show_teach"]),
        "can_play": bool(context["can_play"]),
        "progress_percent": context["progress_percent"],
        "challenge_index": context["challenge_index"],
        "challenge_count": context["challenge_count"],
    }


@app.get("/challenge/{challenge_id}")
def challenge_page(challenge_id: int, request: Request, db: Session = Depends(get_db)):
    """Entorno de juego (micro-reto) en modo enfoque, sin menú de navegación."""
    user = primary_user(db)
    if user is None or needs_onboarding(user):
        return RedirectResponse(url="/onboarding", status_code=302)

    challenge = db.get(Challenge, challenge_id)
    if challenge is None:
        return RedirectResponse(url="/map", status_code=302)

    if lesson_pet_id(challenge.lesson) != current_pet_id(user):
        return RedirectResponse(url="/map", status_code=302)

    refresh_hearts(user, db)
    context = challenge_view_context(db, user, challenge)
    context["challenge_data"] = challenge_payload(context)

    return templates.TemplateResponse(
        request=request,
        name="challenge.html",
        context=context,
    )


@app.get("/challenge/{challenge_id}/fragment")
def challenge_fragment(challenge_id: int, db: Session = Depends(get_db)):
    """Fragmento HTML + datos del siguiente reto, para navegar sin recargar."""
    user = primary_user(db)
    if user is None or needs_onboarding(user):
        return JSONResponse(
            status_code=409,
            content={"status": "error", "redirect": "/onboarding"},
        )

    challenge = db.get(Challenge, challenge_id)
    if challenge is None:
        return JSONResponse(
            status_code=404,
            content={"status": "error", "message": "Reto no encontrado."},
        )

    if lesson_pet_id(challenge.lesson) != current_pet_id(user):
        return JSONResponse(
            status_code=409,
            content={"status": "error", "redirect": "/map", "message": "Ese reto es de otra ruta."},
        )

    refresh_hearts(user, db)
    context = challenge_view_context(db, user, challenge)
    html = templates.get_template("_stage.html").render(**context)

    return {
        "status": "success",
        "html": html,
        "data": challenge_payload(context),
        "xp": user.xp_points,
        "hearts": user.hearts,
        "url": f"/challenge/{challenge.id}",
    }


@app.get("/api/challenge/{challenge_id}")
def api_challenge(challenge_id: int, db: Session = Depends(get_db)):
    """Carga un micro-reto concreto (sin revelar la respuesta correcta)."""
    user = primary_user(db)
    if user is None:
        return JSONResponse(status_code=503, content={"status": "error", "message": "Sin usuario."})
    challenge = db.get(Challenge, challenge_id)
    if challenge is None:
        return JSONResponse(status_code=404, content={"status": "error", "message": "Reto no encontrado."})

    if lesson_pet_id(challenge.lesson) != current_pet_id(user):
        return JSONResponse(
            status_code=409,
            content={"status": "error", "message": "Ese reto pertenece a otra ruta.", "redirect": "/map"},
        )

    refresh_hearts(user, db)
    lesson = challenge.lesson
    pet_id = current_pet_id(user)
    return {
        "status": "success",
        "challenge": challenge_dict(challenge),
        "lesson": {
            "id": lesson.id,
            "title": lesson.title,
            "level_number": lesson.level_number or lesson.order_index,
            "guide_ref": lesson.guide_ref,
            "unit_id": lesson.unit_id,
        },
        "mentor": mentor_dict(pet_id),
        "user": user_dict(user),
        "can_play": user.hearts > 0,
    }


@app.get("/api/lesson/{lesson_id}/challenges")
def api_lesson_challenges(lesson_id: int, db: Session = Depends(get_db)):
    user = primary_user(db)
    lesson = db.get(Lesson, lesson_id)
    if lesson is None:
        return JSONResponse(status_code=404, content={"status": "error", "message": "Nivel no encontrado."})
    if user is not None and lesson_pet_id(lesson) != current_pet_id(user):
        return JSONResponse(status_code=409, content={"status": "error", "message": "Ese nivel pertenece a otra ruta.", "redirect": "/map"})
    return {"status": "success", "lesson_id": lesson.id, "challenges": [challenge_dict(c) for c in ordered_challenges(lesson)]}


@app.get("/register")
def register_page(request: Request, db: Session = Depends(get_db)):
    """Primera experiencia: explica la academia y crea el perfil local."""
    user = primary_user(db)
    if user is not None:
        return RedirectResponse(
            url="/onboarding" if needs_onboarding(user) else "/map",
            status_code=303,
        )

    return templates.TemplateResponse(
        request=request,
        name="register.html",
        context={
            "character": get_pet(DEFAULT_PET_ID),
            "pets": PETS,
            "level": level_info(0),
        },
    )


@app.post("/api/register")
def api_register(payload: RegisterPayload, db: Session = Depends(get_db)):
    """Crea el único perfil local de la academia."""
    user = primary_user(db)
    if user is not None:
        return JSONResponse(
            status_code=409,
            content={
                "success": False,
                "message": "Ya existe un perfil registrado en este equipo.",
                "redirect": "/onboarding" if needs_onboarding(user) else "/map",
            },
        )

    username = payload.username.strip()
    if len(username) < 2 or len(username) > 24:
        return JSONResponse(
            status_code=400,
            content={"success": False, "message": "Tu nombre debe tener entre 2 y 24 caracteres."},
        )

    try:
        user = User(
            username=username,
            hearts=VIDAS_INICIALES,
            streak_days=0,
            xp_points=0,
            last_login_date=_utc_now(),
            active_mentor=Mentor.GATITO,
            character=DEFAULT_PET_ID,
            age_group="12-14",
            daily_goal=2,
            onboarded=False,
        )
        db.add(user)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        return JSONResponse(
            status_code=409,
            content={"success": False, "message": "No se pudo crear el perfil. Intenta de nuevo."},
        )

    return {
        "success": True,
        "redirect": "/onboarding",
        "username": username,
    }


@app.get("/onboarding")
def onboarding_page(request: Request, edit: bool = False, db: Session = Depends(get_db)):
    user = primary_user(db)
    if user is None:
        init_db()
        user = primary_user(db)
    if user is None:
        return RedirectResponse(url="/", status_code=302)

    if user.onboarded and not edit:
        return RedirectResponse(url="/", status_code=302)

    return templates.TemplateResponse(
        request=request,
        name="onboarding.html",
        context={
            "user": user,
            "characters": PETS,
            "character": get_pet(user.character),
            "level": level_info(user.xp),
            "edit": edit,
            "routes": pet_route_summaries(db, user),
        },
    )


@app.post("/api/onboarding")
def save_onboarding(payload: OnboardingPayload, db: Session = Depends(get_db)):
    user = primary_user(db)
    if user is None:
        return JSONResponse(
            status_code=503,
            content={"success": False, "message": "La base de datos aún no está inicializada."},
        )

    if payload.character not in CHARACTERS_BY_ID:
        return JSONResponse(
            status_code=400,
            content={"success": False, "message": "Ese personaje no existe."},
        )

    if payload.age_group not in VALID_AGE_GROUPS:
        return JSONResponse(
            status_code=400,
            content={"success": False, "message": "Ese grupo de edad no es válido."},
        )

    user.character = payload.character
    user.age_group = payload.age_group
    user.daily_goal = payload.daily_goal
    if payload.active_mentor is not None:
        try:
            user.active_mentor = Mentor(payload.active_mentor)
        except ValueError:
            try:
                user.active_mentor = Mentor[payload.active_mentor]
            except KeyError:
                user.active_mentor = pet_mentor(payload.character)
    else:
        # El mentor acompaña siempre a la ruta elegida.
        user.active_mentor = pet_mentor(payload.character)
    user.onboarded = True
    try:
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise

    return {
        "success": True,
        "redirect": "/profile" if payload.edit else "/",
        "character": user.character,
    }


@app.get("/characters")
def characters_page(request: Request, saved: bool = False, db: Session = Depends(get_db)):
    user = primary_user(db)
    if user is None or needs_onboarding(user):
        return RedirectResponse(url="/onboarding", status_code=302)

    register_visit(db, user)
    refresh_hearts(user, db)

    return render_page(
        request,
        "characters.html",
        user,
        "characters",
        saved=saved,
        routes=pet_route_summaries(db, user),
    )


@app.post("/characters/{character_id}")
def select_character(character_id: str, db: Session = Depends(get_db)):
    user = primary_user(db)
    if user is None or needs_onboarding(user):
        return RedirectResponse(url="/onboarding", status_code=303)

    if character_id not in CHARACTERS_BY_ID:
        return RedirectResponse(url="/characters", status_code=303)

    # Elegir un animalito = elegir su ruta completa (mapa, niveles y retos).
    user.character = character_id
    user.active_mentor = pet_mentor(character_id)
    db.commit()

    return RedirectResponse(url="/map", status_code=303)
