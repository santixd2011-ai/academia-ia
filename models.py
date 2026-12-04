"""Modelos ORM de la Academia de IA — hiper-gamificación sobre FastAPI + SQLAlchemy.

Transformación del MVP:

* ``User`` gana mecánicas de juego: ``hearts`` (vidas, default 5),
  ``streak_days`` (racha, default 0), ``xp_points`` (XP, default 0),
  ``last_login_date`` y ``active_mentor`` (``Mentor``).
* Nuevas entidades ``Unit`` (Mundo/Unidad), ``Lesson`` (nivel) y ``Challenge``
  (micro-reto interactivo).
* Se conserva ``UserProgress`` y **alias de compatibilidad** (``lives``, ``xp``,
  ``streak``, ``last_login``) para no romper plantillas ni scripts del MVP.

Compatibilidad hacia atrás: los nombres históricos ``lives``/``xp``/``streak``/
``last_login`` son propiedades Python que leen y escriben las columnas nuevas
``hearts``/``xp_points``/``streak_days``/``last_login_date``. La migración de
esquema (rename de columnas) la hace ``main.ensure_user_schema``.
"""

from __future__ import annotations

import enum
from datetime import datetime, timezone
from typing import Any

from sqlalchemy import (
    JSON,
    Boolean,
    DateTime,
    Enum as SAEnum,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates

from database import Base

# --------------------------------------------------------------------------- #
# Constantes de juego
# --------------------------------------------------------------------------- #
MAX_HEARTS = 5
DEFAULT_HEARTS = 5
DEFAULT_STREAK_DAYS = 0
DEFAULT_XP_POINTS = 0
XP_PER_CHALLENGE = 10
XP_PER_LESSON = XP_PER_CHALLENGE
# Regeneración de vidas: +1 corazón cada N minutos hasta MAX_HEARTS.
HEART_REGEN_MINUTES = 15


def _utc_now() -> datetime:
    """UTC naive: SQLite no conserva tzinfo al leer, unificamos el formato."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


def _enum_values(enum_cls: type[enum.Enum]) -> list[str]:
    """SAEnum `values_callable`: persiste `.value`, no `.name`."""
    return [member.value for member in enum_cls]


# --------------------------------------------------------------------------- #
# Enums
# --------------------------------------------------------------------------- #
class Mentor(str, enum.Enum):
    """Mentor animal que guía cada unidad y acompaña al usuario."""

    GATITO = "Gatito"        # Unidad 1 · Código y Prompts
    ABEJA = "Abeja"          # Unidad 2 · Automatización
    PULPO = "Pulpo"          # Unidad 3 · Visual y Multimodal
    # Reservados para ampliar ("etc." de la especificación):
    LUNA = "Luna"
    BAO = "Bao"
    KIRA = "Kira"
    OLI = "Oli"
    ERI = "Eri"


# Alias amistoso para el código que prefiera `ActiveMentor`.
ActiveMentor = Mentor


class ChallengeType(str, enum.Enum):
    """Tipo de micro-reto interactivo."""

    DRAG_DROP_ORDER = "drag_drop_order"   # arrastrar y soltar en orden correcto
    FILL_BLANK = "fill_blank"             # completar espacios en blanco
    CONNECT_ARROWS = "connect_arrows"     # unir con flechas (matching)
    IDENTIFY_ERROR = "identify_error"     # identificar el error
    EXACT_PARAM = "exact_param"           # escribir el parámetro exacto
    MULTIPLE_CHOICE = "multiple_choice"   # una sola opción correcta
    MULTI_SELECT = "multi_select"         # varias opciones correctas
    FREE_TEXT = "free_text"               # texto libre (heredado del MVP)


# --------------------------------------------------------------------------- #
# ORM
# --------------------------------------------------------------------------- #
class Unit(Base):
    """Mundo / Unidad del árbol de habilidades, guiado por un Mentor."""

    __tablename__ = "units"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    subtitle: Mapped[str] = mapped_column(String(200), nullable=False, default="")
    slug: Mapped[str] = mapped_column(String(80), unique=True, index=True, nullable=False)
    order_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    mentor: Mapped[Mentor] = mapped_column(
        SAEnum(Mentor, native_enum=False, length=20, validate_strings=True, values_callable=_enum_values),
        nullable=False,
        default=Mentor.GATITO,
    )
    icon: Mapped[str] = mapped_column(String(60), nullable=False, default="fa-star")
    color: Mapped[str] = mapped_column(String(20), nullable=False, default="blue")
    # Mascota dueña de esta ruta (`characters.id`). Cada animalito tiene su ruta.
    pet_id: Mapped[str | None] = mapped_column(String(20), nullable=True, index=True)

    lessons: Mapped[list["Lesson"]] = relationship(
        "Lesson", back_populates="unit", order_by="Lesson.order_index",
        cascade="all, delete-orphan",
    )


class User(Base):
    """Usuario de la academia con mecánicas de gamificación."""

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)

    # --- Mecánicas de juego (especificación) ---
    hearts: Mapped[int] = mapped_column(Integer, default=DEFAULT_HEARTS, nullable=False)
    streak_days: Mapped[int] = mapped_column(Integer, default=DEFAULT_STREAK_DAYS, nullable=False)
    xp_points: Mapped[int] = mapped_column(Integer, default=DEFAULT_XP_POINTS, nullable=False)
    last_login_date: Mapped[datetime | None] = mapped_column(
        DateTime, default=_utc_now, nullable=True
    )
    active_mentor: Mapped[Mentor] = mapped_column(
        SAEnum(Mentor, native_enum=False, length=20, validate_strings=True, values_callable=_enum_values),
        nullable=False,
        default=Mentor.GATITO,
    )
    # Regeneración de corazones: marca cuándo se perdió el último corazón.
    last_heart_loss_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True, default=None)

    # --- Datos del MVP (personaje visual, onboarding, etc.) ---
    character: Mapped[str] = mapped_column(String(20), default="milo", nullable=False)
    age_group: Mapped[str] = mapped_column(String(10), default="12-14", nullable=False)
    daily_goal: Mapped[int] = mapped_column(Integer, default=2, nullable=False)
    onboarded: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    progress: Mapped[list["UserProgress"]] = relationship(
        "UserProgress", back_populates="user", cascade="all, delete-orphan"
    )

    # ------------------------------------------------------------------ #
    # Alias de compatibilidad con el MVP (no crean columnas)
    # ------------------------------------------------------------------ #
    @property
    def lives(self) -> int:
        """Alias histórico de ``hearts``."""
        return self.hearts

    @lives.setter
    def lives(self, value: int) -> None:
        self.hearts = max(0, min(MAX_HEARTS, int(value)))

    @property
    def xp(self) -> int:
        """Alias histórico de ``xp_points``."""
        return self.xp_points

    @xp.setter
    def xp(self, value: int) -> None:
        self.xp_points = int(value)

    @property
    def streak(self) -> int:
        """Alias histórico de ``streak_days``."""
        return self.streak_days

    @streak.setter
    def streak(self, value: int) -> None:
        self.streak_days = int(value)

    @property
    def last_login(self) -> datetime | None:
        """Alias histórico de ``last_login_date``."""
        return self.last_login_date

    @last_login.setter
    def last_login(self, value: datetime | None) -> None:
        self.last_login_date = value

    @validates("hearts")
    def _clamp_hearts(self, key: str, value: int) -> int:
        """Clampa 0..MAX_HEARTS en cualquier escritura (no solo vía `lives`)."""
        return max(0, min(MAX_HEARTS, int(value)))

    @property
    def hearts_left(self) -> int:
        return self.hearts

    @property
    def can_play(self) -> bool:
        """False si no quedan corazones: no se puede jugar hasta recargar."""
        return self.hearts > 0


class Lesson(Base):
    """Nivel del mapa de aprendizaje (pertenece a una Unidad/Mundo)."""

    __tablename__ = "lessons"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    type: Mapped[str] = mapped_column(String(50), nullable=False, default="micro_reto")
    order_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    is_locked: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    # Estructura en mundos + referencia a la guía original.
    unit_id: Mapped[int | None] = mapped_column(ForeignKey("units.id", ondelete="CASCADE"), nullable=True)
    guide_ref: Mapped[str] = mapped_column(String(60), nullable=False, default="")
    level_number: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    difficulty: Mapped[str] = mapped_column(String(20), nullable=False, default="Fácil")
    # Bloque de enseñanza que se muestra ANTES de los retos.
    teach: Mapped[dict[str, Any]] = mapped_column(JSON, nullable=False, default=dict)
    mentor: Mapped[Mentor] = mapped_column(
        SAEnum(Mentor, native_enum=False, length=20, validate_strings=True, values_callable=_enum_values),
        nullable=False,
        default=Mentor.GATITO,
    )

    unit: Mapped["Unit | None"] = relationship("Unit", back_populates="lessons")
    challenges: Mapped[list["Challenge"]] = relationship(
        "Challenge", back_populates="lesson", order_by="Challenge.order_index",
        cascade="all, delete-orphan",
    )
    progress: Mapped[list["UserProgress"]] = relationship(
        "UserProgress", back_populates="lesson", cascade="all, delete-orphan"
    )


class Challenge(Base):
    """Micro-reto interactivo dentro de un nivel."""

    __tablename__ = "challenges"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    lesson_id: Mapped[int] = mapped_column(ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False, index=True)
    order_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    challenge_type: Mapped[ChallengeType] = mapped_column(
        SAEnum(ChallengeType, native_enum=False, length=30, validate_strings=True, values_callable=_enum_values),
        nullable=False,
        default=ChallengeType.MULTIPLE_CHOICE,
    )
    prompt: Mapped[str] = mapped_column(Text, nullable=False, default="")
    # `content`: datos específicos del reto (código, huecos, pares, opciones...).
    content: Mapped[dict[str, Any] | list[Any]] = mapped_column(JSON, nullable=False, default=dict)
    options: Mapped[list[Any] | None] = mapped_column(JSON, nullable=True, default=None)
    # `correct_answer`: JSON flexible según tipo (string, lista, mapping...).
    correct_answer: Mapped[Any] = mapped_column(JSON, nullable=False, default=dict)
    hint: Mapped[str] = mapped_column(Text, nullable=False, default="")
    explanation: Mapped[str] = mapped_column(Text, nullable=False, default="")
    difficulty: Mapped[str] = mapped_column(String(20), nullable=False, default="Fácil")
    xp_reward: Mapped[int] = mapped_column(Integer, nullable=False, default=XP_PER_CHALLENGE)

    lesson: Mapped["Lesson"] = relationship("Lesson", back_populates="challenges")


class UserProgress(Base):
    """Relación N:M con datos de completitud: qué nivel completó cada usuario."""

    __tablename__ = "user_progress"
    __table_args__ = (UniqueConstraint("user_id", "lesson_id", name="uq_user_lesson"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    lesson_id: Mapped[int] = mapped_column(ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False)
    completed_at: Mapped[datetime] = mapped_column(DateTime, default=_utc_now, nullable=False)

    user: Mapped["User"] = relationship("User", back_populates="progress")
    lesson: Mapped["Lesson"] = relationship("Lesson", back_populates="progress")


class Attempt(Base):
    """Registro de intentos: permite calcular precisión y promedios reales."""

    __tablename__ = "attempts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    lesson_id: Mapped[int | None] = mapped_column(
        ForeignKey("lessons.id", ondelete="CASCADE"), nullable=True, index=True
    )
    challenge_id: Mapped[int | None] = mapped_column(
        ForeignKey("challenges.id", ondelete="CASCADE"), nullable=True, index=True
    )
    is_correct: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=_utc_now, nullable=False)


# --------------------------------------------------------------------------- #
# Siembra de contenido
# --------------------------------------------------------------------------- #
# El currículo (3 mundos · 6 niveles · 18 retos + bloques de enseñanza) vive en
# `curriculum.py` para mantener este módulo centrado en el ORM. Se importa al
# final para que los enums ya estén definidos (import circular controlado).
from curriculum import (  # noqa: E402,F401
    SEED_LESSON_TITLES,
    SEED_UNIT_NAMES,
    SEED_UNITS,
)
