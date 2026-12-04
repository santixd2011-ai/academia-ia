# Academia de IA — App móvil (MVP Fase 1)

Plataforma gamificada de enseñanza práctica de IA, con interfaz de **aplicación de celular**:
ruta de niveles por unidades, navegación inferior, perfil con logros y retos interactivos.

Stack: FastAPI + SQLAlchemy/SQLite + Jinja2 + TailwindCSS (CDN) + Vanilla JS.

## Ejecutar (lo más fácil)

Doble clic en **`INICIAR.bat`**. El script crea el venv si falta, instala dependencias,
abre el navegador y arranca el servidor en `http://127.0.0.1:8000`.

Alternativa PowerShell:

```powershell
.\INICIAR.ps1
```

Si PowerShell bloquea scripts: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.

## Instalación manual

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Abrir http://127.0.0.1:8000. Documentación API: http://127.0.0.1:8000/docs.

## Pantallas

| Ruta | Descripción |
|------|-------------|
| `/` | **Ruta**: saludo, CTA "Continuar", progreso y nodos agrupados por unidades. |
| `/levels` | **Niveles**: catálogo filtrable (todos / disponibles / completados / bloqueados). |
| `/lesson/{id}` | **Reto**: instrucción, textarea, comprobación vía fetch y recompensa. |
| `/profile` | **Perfil**: nivel, XP para el siguiente, racha, vidas y logros. |

## Cómo crecen los niveles

Los niveles se definen en `SEED_LESSONS` y se agrupan en `UNITS` dentro de `main.py`.
`init_db()` siembra/actualiza las lecciones en cada arranque, por lo que añadir un nivel
nuevo a `SEED_LESSONS` (y su reto en `CHALLENGES`) hace que aparezca automáticamente
en la ruta, en el catálogo y en el perfil, sin migraciones manuales.

Unidades actuales:

1. **Fundamentos** — Prompting Básico, Ingeniería de Contexto
2. **Conocimiento aplicado** — RAG y Búsqueda Semántica, Evaluación de Modelos
3. **Agentes avanzados** — Agentes y Herramientas, Seguridad y Límites, Memoria y Estado

## Estructura

```
.
├── INICIAR.bat / INICIAR.ps1  # Lanzadores ejecutables
├── main.py                    # Rutas, seed, lógica de niveles y validación
├── database.py                # Engine y sesiones SQLite
├── models.py                  # User, Lesson, UserProgress
├── requirements.txt
├── academia_ia.db             # Se crea automáticamente
├── templates/
│   ├── base.html              # Shell móvil + navbar inferior
│   ├── index.html             # Ruta
│   ├── levels.html            # Catálogo
│   ├── lesson.html            # Reto
│   └── profile.html           # Perfil
└── static/app.css
```
