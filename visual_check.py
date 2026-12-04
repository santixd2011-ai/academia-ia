"""Captura visual del flujo completo con Playwright (solo verificación).

Mascota propia + ruta propia + enseñanza antes de preguntar + menús de
respuesta. Guarda capturas en `_shots`.
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright
from sqlalchemy import delete

from database import SessionLocal
from models import User, UserProgress

BASE = "http://127.0.0.1:8000"
OUT = Path("_shots")
OUT.mkdir(exist_ok=True)

MOBILE = {"width": 430, "height": 932}


def reset_demo_user():
    with SessionLocal() as db:
        user = db.query(User).order_by(User.id).first()
        db.execute(delete(UserProgress))
        user.xp = 0
        user.lives = 5
        user.streak = 1
        user.character = "milo"
        user.age_group = "12-14"
        user.daily_goal = 2
        user.onboarded = False
        db.commit()


def audit(page, label):
    data = page.evaluate(
        """() => {
            const root = getComputedStyle(document.documentElement);
            const body = getComputedStyle(document.body);
            return {
                brand: root.getPropertyValue('--brand').trim(),
                bg: root.getPropertyValue('--bg').trim(),
                bodyFont: body.fontFamily.split(',')[0],
                pageScrollX: document.documentElement.scrollWidth - document.documentElement.clientWidth,
                title: document.title,
                navItems: document.querySelectorAll('.nav-item').length,
            };
        }"""
    )
    print(f"[{label}] brand={data['brand']} title={data['title']} nav={data['navItems']} scrollX={data['pageScrollX']}")
    return data


def main():
    errors = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport=MOBILE, device_scale_factor=2)
        page.emulate_media(reduced_motion="reduce")
        page.set_default_timeout(60000)
        page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        page.on("pageerror", lambda err: errors.append(str(err)))

        # Onboarding
        page.goto(BASE + "/", wait_until="networkidle")
        page.screenshot(animations="disabled", timeout=60000, path=str(OUT / "01-onboarding-bienvenida.png"))
        page.get_by_role("button", name="Empezar").click(); page.wait_for_timeout(300)
        page.get_by_role("button", name="Continuar").click(); page.wait_for_timeout(300)
        page.locator('[data-character="bea"]').click(); page.wait_for_timeout(350)
        page.screenshot(animations="disabled", timeout=60000, path=str(OUT / "03-onboarding-personajes.png"))
        page.get_by_role("button", name="Continuar").click(); page.wait_for_timeout(300)
        page.locator('[data-goal="3"]').click(); page.wait_for_timeout(200)
        page.get_by_role("button", name="Continuar").click(); page.wait_for_timeout(300)
        page.get_by_role("button", name="Entrar a mi ruta").click(); page.wait_for_load_state("networkidle")

        # Ruta (mapa) de Bea
        audit(page, "ruta-bea")
        page.screenshot(animations="disabled", timeout=60000, path=str(OUT / "06-ruta.png"), full_page=True)

        # Niveles
        page.get_by_role("link", name="Niveles").click(); page.wait_for_load_state("networkidle")
        audit(page, "niveles"); page.screenshot(animations="disabled", timeout=60000, path=str(OUT / "07-niveles.png"), full_page=True)

        # Compañeros -> elegir Oli (su ruta)
        page.get_by_role("link", name="Mentor").click(); page.wait_for_load_state("networkidle")
        audit(page, "companeros"); page.screenshot(animations="disabled", timeout=60000, path=str(OUT / "08-personajes.png"), full_page=True)
        page.get_by_role("button", name="Elegir a Oli").first.click(); page.wait_for_load_state("networkidle")
        audit(page, "oli-ruta"); page.screenshot(animations="disabled", timeout=60000, path=str(OUT / "09-personajes-oli.png"), full_page=True)

        # Perfil
        page.get_by_role("link", name="Perfil").click(); page.wait_for_load_state("networkidle")
        audit(page, "perfil"); page.screenshot(animations="disabled", timeout=60000, path=str(OUT / "10-perfil.png"), full_page=True)

        # Reto: enseñanza antes de preguntar + responder
        page.goto(BASE + "/map", wait_until="networkidle")
        href = page.locator("a[href^='/challenge/']").first.get_attribute("href")
        page.goto(BASE + href, wait_until="networkidle"); page.wait_for_timeout(300)
        page.screenshot(animations="disabled", timeout=60000, path=str(OUT / "11-leccion.png"), full_page=True)
        if page.evaluate("() => document.getElementById('check-btn').dataset.mode") == "start":
            page.click("#check-btn"); page.wait_for_timeout(300)
        page.screenshot(animations="disabled", timeout=60000, path=str(OUT / "12-reto.png"), full_page=True)
        # responder si es elección simple
        if page.locator("#interaction .choice").count():
            page.locator("#interaction .choice").first.click(); page.wait_for_timeout(200)
            page.click("#check-btn"); page.wait_for_timeout(500)
            page.screenshot(animations="disabled", timeout=60000, path=str(OUT / "13-respuesta.png"), full_page=True)

        browser.close()

    print("Errores de consola:", errors or "ninguno")
    print("Capturas en:", OUT.resolve())


if __name__ == "__main__":
    if "--reset" in sys.argv:
        reset_demo_user()
        print("Usuario demo reiniciado al onboarding.")
    main()
