"""Deja al usuario demo en un estado presentable para la demo.

Milo, onboarding completo, meta de 2 niveles, 10 XP y el primer nivel hecho.
"""

from sqlalchemy import select

from database import SessionLocal
from models import User, UserProgress

DEMO_STATE = {
    "character": "milo",
    "age_group": "12-14",
    "daily_goal": 2,
    "onboarded": True,
    "xp": 10,
    "streak": 1,
    "lives": 5,
}

with SessionLocal() as session:
    user = session.scalars(select(User).order_by(User.id).limit(1)).first()
    if user is None:
        raise SystemExit("No hay usuario demo; arranca la app una vez para crearlo.")

    for field, value in DEMO_STATE.items():
        setattr(user, field, value)

    session.query(UserProgress).filter(UserProgress.user_id == user.id).delete()
    # resuelve un nivel real (no hardcodea id=1, que puede no existir tras migración)
    from models import Lesson
    lesson = session.scalars(
        select(Lesson).where(Lesson.unit_id.isnot(None)).order_by(Lesson.order_index).limit(1)
    ).first()
    if lesson is None:
        raise SystemExit("No hay niveles sembrados; ejecuta init_db primero.")
    session.add(UserProgress(user_id=user.id, lesson_id=lesson.id))
    session.commit()

    print(
        f"Usuario demo listo: {user.username} · {user.character} · "
        f"{user.xp} XP · racha {user.streak} · vidas {user.lives} · "
        f"meta {user.daily_goal} · onboarding {user.onboarded}"
    )
