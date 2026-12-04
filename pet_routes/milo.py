"""Ruta de Milo 🐱 · prompts claros e IA local.

Etapa 1 · Básico: qué es un prompt y cómo dar rol, formato y tono.
Etapa 2 · Intermedio: IA local con Ollama, listar y arrancar modelos.
Etapa 3 · Avanzado: privacidad local vs nube y rutina diaria.
"""

from __future__ import annotations

from pet_routes._shared import exact, fill, lesson, mc, ms, order, teach

LESSONS = [
    lesson(
        "Un prompt es una instrucción clara",
        "Aprende qué es un prompt y por qué la claridad lo cambia todo.",
        "Fácil",
        teach(
            hook="¿Le pedirías a alguien «hazlo» sin decir qué, cómo ni para qué?",
            concept=(
                "Un prompt es la instrucción que le das a la IA. Si dices qué quieres, "
                "para qué y en qué formato, la respuesta deja de ser una lotería."
            ),
            steps=["Di qué quieres.", "Di para qué lo quieres.", "Di en qué formato lo quieres."],
            example="Resume este texto en 3 líneas para un compañero de clase, tono sencillo.",
            terms=[("Prompt", "La instrucción que le das a la IA."), ("Formato", "Cómo quieres la respuesta: lista, tabla, párrafo…")],
            mentor_line="Miau. Una frase clara vale más que diez vagas.",
        ),
        [
            mc(
                "¿Qué es un prompt?",
                ["La instrucción que le das a la IA", "El cable del ordenador", "Un tipo de pantalla", "Una contraseña"],
                "La instrucción que le das a la IA",
                "Piensa en lo que tú escribes antes de que la IA responda.",
                "El prompt es tu instrucción: lo que pides y cómo lo pides.",
            ),
            order(
                "Ordena un prompt claro.",
                ["Qué formato quieres", "Qué quieres", "Para qué lo quieres"],
                ["Qué quieres", "Para qué lo quieres", "Qué formato quieres"],
                "Primero el objetivo, luego el uso, al final el formato.",
                "Objetivo → uso → formato. Así la IA no tiene que adivinar.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "Rol, formato y tono",
        "Las tres piezas que convierten un prompt normal en uno excelente.",
        "Fácil",
        teach(
            hook="La misma petición puede sonar a profesor, a amigo o a robot. Tú eliges.",
            concept=(
                "Rol: quién debe ser la IA. Formato: cómo quieres la respuesta. "
                "Tono: cómo debe sonar. Con esas tres piezas controlas el resultado."
            ),
            steps=["Asigna un rol.", "Pide un formato concreto.", "Elige el tono."],
            example="Actúa como profesor de ciencias. Explícame la fotosíntesis en 3 bullets, tono sencillo.",
            terms=[("Rol", "El papel que le pides a la IA."), ("Tono", "El estilo: sencillo, formal, divertido…")],
            mentor_line="Rol + formato + tono. Esa es la receta, miau.",
        ),
        [
            mc(
                "¿Cuál de estos prompts es más claro?",
                [
                    "Actúa como profe. Explícame la fotosíntesis en 3 bullets, tono sencillo.",
                    "Explícame cosas.",
                    "Háblame de biología.",
                    "Escribe algo bonito.",
                ],
                "Actúa como profe. Explícame la fotosíntesis en 3 bullets, tono sencillo.",
                "Busca el que tiene rol, formato y tono.",
                "El prompt completo dice quién, qué formato y qué tono.",
            ),
            fill(
                "Completa el prompt con rol, tema y tono.",
                "Actúa como [BLANK_1]. Explícame [BLANK_2] en 3 bullets con tono [BLANK_3].",
                ["BLANK_1", "BLANK_2", "BLANK_3"],
                ["sencillo", "profesor de ciencias", "la fotosíntesis", "mañana", "rápido"],
                {"BLANK_1": "profesor de ciencias", "BLANK_2": "la fotosíntesis", "BLANK_3": "sencillo"},
                "Rol primero, tema después, tono al final.",
                "Rol: profesor de ciencias. Tema: la fotosíntesis. Tono: sencillo.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "IA local con Ollama",
        "Descubre cómo usar una IA que corre en tu propio equipo.",
        "Medio",
        teach(
            hook="¿Y si la IA funcionara sin internet y sin enviar tus datos a nadie?",
            concept=(
                "Ollama ejecuta modelos de IA en tu ordenador. Tus textos no salen de tu "
                "equipo, así que es ideal para apuntes, documentos y pruebas."
            ),
            steps=["Instala Ollama.", "Descarga un modelo.", "Arranca el modelo y escribe tu prompt."],
            example="ollama run qwen2.5",
            terms=[("Modelo local", "Una IA que corre en tu equipo, no en la nube."), ("Ollama", "Programa que descarga y ejecuta modelos locales.")],
            mentor_line="Sin nube, sin sustos. Tu equipo, tus datos.",
        ),
        [
            mc(
                "¿Cuál es la ventaja principal de una IA local?",
                ["Tus datos no salen de tu equipo", "Responde siempre mejor", "No necesita modelo", "Funciona sin escribir prompts"],
                "Tus datos no salen de tu equipo",
                "Piensa en privacidad, no en velocidad.",
                "La IA local procesa todo en tu equipo: nada viaja a un servidor externo.",
                terminal="Objetivo: entender por qué usar un modelo local",
            ),
            exact(
                "¿Con qué comando arrancas el modelo Qwen 2.5 en Ollama?",
                ["ollama run qwen2.5", "make run", "openai start", "pip install ollama"],
                "ollama run qwen2.5",
                "Empieza por «ollama run» y añade el modelo.",
                "«ollama run qwen2.5» descarga (si hace falta) y arranca el modelo en tu equipo.",
                difficulty="Medio",
                terminal="Objetivo: arrancar Qwen 2.5 con Ollama",
            ),
        ],
    ),
    lesson(
        "Listar y elegir modelos",
        "Aprende a ver qué modelos tienes y a elegir el adecuado.",
        "Medio",
        teach(
            hook="No todos los modelos sirven para todo. ¿Cómo sabes cuál tienes instalado?",
            concept=(
                "«ollama list» muestra los modelos descargados. Elige uno pequeño para tu "
                "primer equipo y uno más grande cuando tengas más memoria."
            ),
            steps=["Abre la terminal.", "Ejecuta ollama list.", "Elige un modelo y pruébalo."],
            example="ollama list\nollama run qwen2.5",
            terms=[("ollama list", "Comando que muestra los modelos descargados."), ("Memoria", "RAM o VRAM disponible para cargar el modelo.")],
            mentor_line="Primero mira lo que tienes; luego eliges.",
        ),
        [
            mc(
                "¿Qué comando muestra los modelos que ya descargaste?",
                ["ollama list", "ollama delete", "ollama web", "ollama mail"],
                "ollama list",
                "Es el comando que hace una lista.",
                "«ollama list» enseña nombre, tamaño y fecha de cada modelo local.",
            ),
            order(
                "Ordena el flujo para usar un modelo local.",
                ["Probar un prompt", "Instalar Ollama", "Ejecutarlo con ollama run", "Descargar un modelo"],
                ["Instalar Ollama", "Descargar un modelo", "Ejecutarlo con ollama run", "Probar un prompt"],
                "Instalar → descargar → ejecutar → probar.",
                "Ese es el orden: sin instalar no hay modelo, sin modelo no hay prueba.",
                difficulty="Medio",
            ),
        ],
    ),
    lesson(
        "Privacidad: local vs nube",
        "Qué datos pueden salir de tu equipo y cuáles nunca deberían salir.",
        "Difícil",
        teach(
            hook="Una IA en la nube es cómoda, pero todo lo que pegas viaja fuera.",
            concept=(
                "Antes de pegar algo en una IA, pregúntate: ¿esto es un secreto? Si lo es, "
                "usa un modelo local o quita los datos personales antes de enviarlo."
            ),
            steps=["Clasifica el dato.", "Quita nombres y números.", "Usa local si es sensible."],
            example="Antes: «Juan Pérez, DNI 123…». Después: «un cliente, importe 1.200 €».",
            terms=[("Dato sensible", "Información que puede identificar o perjudicar a alguien."), ("Anonimizar", "Quitar los datos personales antes de compartir.")],
            mentor_line="Si dudas, no lo pegues. Miau.",
        ),
        [
            ms(
                "¿Qué datos NO deberías pegar en una IA en la nube?",
                [
                    "Contraseñas",
                    "Datos médicos personales",
                    "Documentos con datos de clientes",
                    "El clima de mañana",
                    "Una receta de cocina",
                ],
                ["Contraseñas", "Datos médicos personales", "Documentos con datos de clientes"],
                "Tres de esas opciones pueden hacer daño si se filtran.",
                "Contraseñas, salud y datos de clientes son sensibles: mejor local o anonimizados.",
                difficulty="Difícil",
            ),
            mc(
                "Quieres resumir un informe con datos de clientes. ¿Qué haces?",
                [
                    "Usar un modelo local con Ollama",
                    "Pegarlo entero en una IA pública",
                    "Publicarlo para pedir ayuda",
                    "Enviarlo por correo a cualquiera",
                ],
                "Usar un modelo local con Ollama",
                "El informe tiene datos que no deben salir.",
                "Con Ollama el informe se procesa en tu equipo y los datos no viajan.",
                difficulty="Difícil",
            ),
        ],
    ),
    lesson(
        "Tu rutina diaria con IA",
        "Convierte lo aprendido en una rutina de 5 minutos.",
        "Difícil",
        teach(
            hook="Saber prompts está bien. Usarlos todos los días es lo que cambia tu semana.",
            concept=(
                "Elige una tarea pequeña, escribe un prompt con rol, formato y tono, revisa "
                "la respuesta y ajusta una sola cosa. Repite mañana."
            ),
            steps=["Elige una tarea.", "Escribe el prompt.", "Revisa y ajusta una cosa."],
            example="Tarea: resumir apuntes. Prompt: «Actúa como tutor. Resume en 5 bullets, tono claro».",
            terms=[("Rutina", "Repetir un proceso pequeño cada día."), ("Ajuste", "Cambiar una sola pieza y comparar.")],
            mentor_line="Cinco minutos al día ganan a una hora una vez al mes.",
        ),
        [
            order(
                "Ordena tu rutina diaria con IA.",
                ["Ajusta una sola cosa", "Elige una tarea pequeña", "Revisa la respuesta", "Escribe un prompt con rol, formato y tono"],
                ["Elige una tarea pequeña", "Escribe un prompt con rol, formato y tono", "Revisa la respuesta", "Ajusta una sola cosa"],
                "Tarea → prompt → revisión → ajuste.",
                "Ese ciclo corto es el que mejora tus resultados día a día.",
                difficulty="Difícil",
            ),
            ms(
                "¿Qué hábitos te hacen mejor con IA?",
                [
                    "Guardar tus mejores prompts",
                    "Revisar antes de copiar",
                    "Usar local para datos sensibles",
                    "Copiar sin leer",
                    "Pegar contraseñas para «probar»",
                ],
                ["Guardar tus mejores prompts", "Revisar antes de copiar", "Usar local para datos sensibles"],
                "Tres hábitos te protegen y te hacen más rápido.",
                "Guardar, revisar y proteger tus datos. Copiar sin leer o pegar secretos es lo contrario.",
                difficulty="Difícil",
            ),
        ],
    ),
]
