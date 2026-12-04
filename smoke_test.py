"""Smoke test HTTP del flujo completo: mascotas, rutas, menús y progreso.

Cada animalito tiene su nombre (nunca 'Academia de IA'), su paleta, su ruta,
su enseñanza, sus preguntas y sus respuestas. Requiere el servidor en :8000.
"""

import json
import re
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8000"

PETS = ["milo", "luna", "bea", "bao", "kira", "oli", "eri"]
PET_NAMES = {
    "milo": "Milo", "luna": "Luna", "bea": "Bea", "bao": "Bao",
    "kira": "Kira", "oli": "Oli", "eri": "Eri",
}


def get(path):
    request = urllib.request.Request(BASE + path, method="GET")
    try:
        with urllib.request.urlopen(request) as response:
            return response.status, response.geturl(), response.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        return error.code, path, error.read().decode("utf-8")


def post_json(path, payload):
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        BASE + path, data=data, method="POST",
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read().decode("utf-8"))


def post_form(path):
    request = urllib.request.Request(BASE + path, data=b"", method="POST")
    try:
        with urllib.request.urlopen(request) as response:
            return response.status, response.geturl()
    except urllib.error.HTTPError as error:
        return error.code, path


def palette_of(html):
    match = re.search(r"--brand:\s*(#[0-9A-Fa-f]{6})", html)
    return match.group(1) if match else None


failures = []


def check(name, condition, detail=""):
    print(("PASS  " if condition else "FAIL  ") + name + (f"  [{detail}]" if detail else ""))
    if not condition:
        failures.append(name)


# 1. Onboarding accesible, 7 mascotas, nombre propio (no 'Academia de IA')
status, final_url, html = get("/onboarding")
check("GET /onboarding responde 200", status == 200, str(status))
check("Onboarding muestra las 7 mascotas", html.count("data-character=") == 7, str(html.count("data-character=")))
check("Sin marca 'Academia de IA'", "Academia de IA" not in html and "Academia IA" not in html)
check("Onboarding usa paleta de Milo por defecto", palette_of(html) == "#0EA5A4", str(palette_of(html)))

# 2. Guardar onboarding con otra mascota (Bao) -> su paleta y su ruta
status, data = post_json("/api/onboarding", {
    "character": "bao", "age_group": "12-14", "daily_goal": 3, "edit": False,
})
check("POST /api/onboarding guarda", status == 200 and data.get("success") is True, str(data))
check("Onboarding redirige a la ruta", data.get("redirect") == "/", str(data.get("redirect")))

status, final_url, html = get("/")
check("GET / tras onboarding responde 200", status == 200, str(status))
check("Ruta usa paleta de Bao", palette_of(html) == "#6366F1", str(palette_of(html)))
check("App se llama Bao, no Academia de IA", "Bao" in html and "Academia de IA" not in html and "Academia IA" not in html)
check("Header muestra el XP", 'id="xp-display"' in html)
check("Menú tiene 4 pestañas", html.count("nav-item") >= 4, str(html.count("nav-item")))

# 3. La mascota activa tiene su propia ruta (per-pet)
status, _, body = get("/api/map")
data = json.loads(body)
check("GET /api/map 200", status == 200, str(status))
check("Ruta de Bao: pet Bao", data.get("pet_name") == "Bao", str(data.get("pet_name")))
check("Bao tiene su ruta (3 etapas, 6 niveles)", data.get("total_lessons") == 6 and len(data["units"]) == 3,
      f"{data.get('total_lessons')} / {len(data.get('units', []))}")
check("Bao: enseñanza antes de preguntar (teach)", all(
    len(u["lessons"]) == 2 for u in data["units"]))
stats = data.get("stats", {})
for key in ["progress_percent", "accuracy", "score", "total_xp", "avg_xp", "completed_count", "total_lessons", "streak_days"]:
    check(f"stats incluye '{key}'", key in stats, str(stats.get(key)))

# unidades y retos de Bao
first_unit = data["units"][0]
check("Unidad de Bao menciona Bao", "Bao" in first_unit["name"], first_unit["name"])
first_challenge_id = data["current_challenge_id"]

# 4. Páginas con nombre de mascota + paleta
for path in ["/levels", "/profile", "/characters"]:
    status, final_url, html = get(path)
    check(f"GET {path} responde 200", status == 200, str(status))
    check(f"{path} sin 'Academia de IA'", "Academia de IA" not in html and "Academia IA" not in html)
    check(f"{path} usa paleta de Bao", palette_of(html) == "#6366F1", str(palette_of(html)))

# 5. Reto interactivo: enseñanza antes de preguntar + menús
status, final_url, html = get(f"/challenge/{first_challenge_id}")
check("GET /challenge responde 200", status == 200, str(status))
check("Reto tiene bloque de enseñanza", "teach-panel" in html)
check("Reto tiene fase 'Primero aprendemos'", "Primero aprendemos" in html)
check("Reto tiene zona de interacción (menús)", 'id="interaction"' in html)
check("Reto tiene botón COMPROBAR", 'id="check-btn"' in html)
check("Reto no filtra correct_answer", "correct_answer" not in html)
check("Reto menciona Bao", "Bao" in html)

# 6. API de reto sin respuesta correcta
status, _, body = get(f"/api/challenge/{first_challenge_id}")
challenge = json.loads(body).get("challenge", {})
check("GET /api/challenge 200", status == 200, str(status))
check("challenge_dict no expone correct_answer", "correct_answer" not in challenge)

# 7. Validación de respuesta (respuesta vacía no gasta corazón)
status, data = post_json("/api/validate_answer", {"challenge_id": first_challenge_id, "answer": ""})
check("Respuesta vacía no es intento incorrecto", data.get("reason") == "empty_answer", str(data.get("reason")))

# 8. Cambiar mascota = elegir su ruta
status, final_url = post_form("/characters/kira")
check("POST /characters/kira redirige a su ruta", status in (200, 303) and ("/map" in final_url or "/characters" in final_url), final_url)
status, _, body = get("/api/map")
data = json.loads(body)
check("Ruta usa paleta/name de Kira", data.get("pet_name") == "Kira", str(data.get("pet_name")))
status, final_url, html = get("/")
check("Ruta usa paleta de Kira", palette_of(html) == "#65A30D", str(palette_of(html)))
check("App se llama Kira", "Kira" in html and "Academia de IA" not in html)

# 9. Cada mascota tiene su propia ruta y nombre
for pet in PETS:
    post_form(f"/characters/{pet}")
    status, _, body = get("/api/map")
    data = json.loads(body)
    ok = (
        status == 200
        and data.get("pet_name") == PET_NAMES[pet]
        and data.get("total_lessons") == 6
        and len(data.get("units", [])) == 3
        and data.get("pet_id") == pet
    )
    check(f"Mascota {PET_NAMES[pet]}: nombre + ruta propia (6 niveles)", ok,
          f"{data.get('pet_name')} / {data.get('total_lessons')}")
    status, final_url, html = get("/map")
    check(f"Mapa de {PET_NAMES[pet]}: nombre propio, sin 'Academia de IA'",
          PET_NAMES[pet] in html and "Academia de IA" not in html and "Academia IA" not in html)

# 10. Los avatares existen
for slug in PETS:
    status, final_url, body = get(f"/static/characters/{slug}.svg")
    check(f"Avatar {slug}.svg disponible", status == 200 and "<svg" in body, str(status))

# 11. Volver a Milo
post_form("/characters/milo")
status, final_url, html = get("/")
check("App vuelve a Milo", palette_of(html) == "#0EA5A4" and "Milo" in html, str(palette_of(html)))

print()
print("FALLOS:", len(failures))
if failures:
    print("\n".join("- " + name for name in failures))
