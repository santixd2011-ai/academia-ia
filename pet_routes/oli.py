"""Ruta de Oli 🐙 · creatividad, imágenes y visión.

Etapa 1 · Básico: describir una imagen con palabras y elegir estilo.
Etapa 2 · Intermedio: parámetros de Midjourney y hacer que la IA lea una foto.
Etapa 3 · Avanzado: iterar una idea y entrenar la creatividad cada día.
"""

from __future__ import annotations

from pet_routes._shared import exact, fill, lesson, mc, ms, order, teach

LESSONS = [
    lesson(
        "Describe lo que imaginas",
        "Una imagen clara empieza con una descripción clara.",
        "Fácil",
        teach(
            hook="«Un dibujo bonito» puede ser cualquier cosa. «Un gato naranja durmiendo en una ventana» ya es una imagen.",
            concept=(
                "Para pedir una imagen describe: qué (sujeto), cómo (estilo), dónde (fondo) "
                "y en qué formato. Cuanto más concreto, menos tiene que adivinar la IA."
            ),
            steps=["Di el sujeto.", "Di el estilo.", "Di el fondo y el formato."],
            example="«Un zorro de papel en un bosque nevado, estilo acuarela, horizontal».",
            terms=[("Sujeto", "Lo principal de la imagen."), ("Estilo", "Cómo se ve: foto, acuarela, 3D…")],
            mentor_line="Ocho brazos, mil ideas. Pero una idea se describe con palabras.",
        ),
        [
            mc(
                "¿Cuál de estas descripciones produce una imagen más clara?",
                [
                    "Un faro rojo en un acantilado, estilo acuarela, al atardecer",
                    "Algo bonito",
                    "Hazme un dibujo",
                    "Una cosa azul",
                ],
                "Un faro rojo en un acantilado, estilo acuarela, al atardecer",
                "Busca sujeto, estilo y momento del día.",
                "Sujeto + estilo + luz. Esa descripción deja poco a la improvisación.",
            ),
            order(
                "Ordena una buena descripción de imagen.",
                ["Estilo y fondo", "Sujeto", "Formato"],
                ["Sujeto", "Estilo y fondo", "Formato"],
                "Primero el qué, luego el cómo y dónde, al final el formato.",
                "Sujeto → estilo y fondo → formato. Así la imagen se parece a tu idea.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "Estilo y colores",
        "El estilo es lo que hace que dos imágenes se sientan de la misma familia.",
        "Fácil",
        teach(
            hook="La misma escena en acuarela, en foto o en 3D cuenta historias distintas.",
            concept=(
                "Elige un estilo (foto, ilustración, acuarela, pixel art), una paleta "
                "(cálida, fría, pastel) y una luz (suave, dramática). Repite esas palabras "
                "en tus siguientes imágenes para mantener la coherencia."
            ),
            steps=["Elige el estilo.", "Elige la paleta.", "Repite las palabras clave."],
            example="«Ilustración plana, paleta pastel, luz suave, fondo crema».",
            terms=[("Paleta", "El conjunto de colores."), ("Coherencia", "Que todas las imágenes parezcan de la misma serie.")],
            mentor_line="Un estilo repetido se convierte en tu firma.",
        ),
        [
            fill(
                "Completa la descripción de estilo.",
                "Quiero una [BLANK_1] con paleta [BLANK_2] y luz suave.",
                ["BLANK_1", "BLANK_2"],
                ["ilustración", "pastel", "contraseña", "factura"],
                {"BLANK_1": "ilustración", "BLANK_2": "pastel"},
                "Elige un tipo de imagen y una familia de colores.",
                "Ilustración + pastel describe el estilo y la paleta. Así se mantiene la coherencia.",
                difficulty="Fácil",
            ),
            mc(
                "¿Para qué sirve repetir las mismas palabras de estilo?",
                [
                    "Para que varias imágenes parezcan de la misma serie",
                    "Para que la IA vaya más rápido",
                    "Para gastar menos",
                    "Para que salgan más grandes",
                ],
                "Para que varias imágenes parezcan de la misma serie",
                "Piensa en coherencia visual.",
                "Repetir estilo y paleta mantiene la familia visual entre imágenes.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "Midjourney y sus parámetros",
        "Los parámetros afinan la imagen sin cambiar la idea.",
        "Medio",
        teach(
            hook="Dos imágenes casi iguales, pero una usa tu personaje favorito. ¿Qué cambió?",
            concept=(
                "En Midjourney, los parámetros van al final del prompt y empiezan por «--». "
                "«--cref» usa una imagen de referencia de personaje para mantener su cara o "
                "estilo. «--ar 16:9» cambia la proporción."
            ),
            steps=["Escribe la descripción.", "Añade el parámetro al final.", "Ajusta sin cambiar la idea."],
            example="«retrato de una exploradora, acuarela --cref https://… --ar 3:2».",
            terms=[("Parámetro", "Una opción que empieza por «--»."), ("--cref", "Referencia de personaje para mantener su aspecto.")],
            mentor_line="El parámetro no cambia la idea: la afina.",
        ),
        [
            exact(
                "¿Qué parámetro mantiene el aspecto de un personaje de referencia?",
                ["--cref", "--ar", "--fast", "--v"],
                "--cref",
                "«cref» viene de character reference.",
                "--cref (character reference) mantiene el personaje; --ar cambia la proporción.",
                difficulty="Medio",
                terminal="Objetivo: mantener el mismo personaje entre imágenes",
            ),
            mc(
                "¿Dónde van los parámetros en un prompt de Midjourney?",
                [
                    "Al final, empezando por «--»",
                    "Al principio, entre comillas",
                    "En el nombre del archivo",
                    "No se pueden usar",
                ],
                "Al final, empezando por «--»",
                "Mira cómo empiezan los parámetros.",
                "Los parámetros van al final y empiezan por «--», como --ar o --cref.",
                difficulty="Medio",
            ),
        ],
    ),
    lesson(
        "Que la IA lea una imagen",
        "La visión artificial convierte una foto en información útil.",
        "Medio",
        teach(
            hook="¿Y si pudieras subir una foto y preguntar «qué dice este cartel»?",
            concept=(
                "Los modelos con visión leen imágenes: texto, objetos, personas y contexto. "
                "Sirven para transcribir un cartel, describir una captura o revisar un diseño. "
                "Revisa siempre lo que devuelven: pueden confundirse."
            ),
            steps=["Sube la imagen.", "Pregunta algo concreto.", "Revisa la respuesta."],
            example="«¿Qué texto aparece en esta captura? Transcríbelo tal cual».",
            terms=[("Visión", "Capacidad de analizar imágenes."), ("Transcribir", "Pasar lo que se ve a texto.")],
            mentor_line="Una foto también se puede leer. Pregunta concreto.",
        ),
        [
            mc(
                "¿Para qué sirve un modelo con visión?",
                [
                    "Para leer y describir imágenes",
                    "Para imprimir en color",
                    "Para cambiar la batería",
                    "Para ordenar archivos por fecha",
                ],
                "Para leer y describir imágenes",
                "Piensa en «ver» y «entender» una foto.",
                "La visión permite transcribir texto, describir escenas y revisar capturas.",
                difficulty="Medio",
            ),
            ms(
                "¿Qué tareas puedes hacer con visión?",
                [
                    "Transcribir un cartel",
                    "Describir una captura de pantalla",
                    "Revisar si un diseño tiene un error",
                    "Cambiar la contraseña del wifi",
                    "Aumentar el volumen",
                ],
                ["Transcribir un cartel", "Describir una captura de pantalla", "Revisar si un diseño tiene un error"],
                "Tres tareas son visuales; dos no tienen nada que ver.",
                "Leer, describir y revisar son tareas de visión. Cambiar ajustes del equipo no.",
                difficulty="Medio",
            ),
        ],
    ),
    lesson(
        "Iterar una idea",
        "La primera imagen es un borrador, no el resultado final.",
        "Difícil",
        teach(
            hook="Nadie acierta a la primera. Los buenos resultados salen de tres o cuatro intentos.",
            concept=(
                "Iterar es cambiar una sola cosa por versión: la luz, el encuadre, el color. "
                "Guarda las versiones que funcionan y anota qué palabra produjo el cambio."
            ),
            steps=["Genera una versión.", "Cambia una sola cosa.", "Guarda la mejor."],
            example="Versión 1: día. Versión 2: atardecer. Versión 3: atardecer con niebla.",
            terms=[("Iterar", "Repetir mejorando una cosa cada vez."), ("Borrador", "Una versión que aún no es final.")],
            mentor_line="La creatividad también se entrena con repeticiones.",
        ),
        [
            order(
                "Ordena el ciclo de iteración.",
                ["Guarda la mejor versión", "Genera una versión", "Cambia una sola cosa"],
                ["Genera una versión", "Cambia una sola cosa", "Guarda la mejor versión"],
                "Genera, ajusta y conserva.",
                "Generar → cambiar una cosa → guardar. Así aprendes qué palabra funciona.",
                difficulty="Difícil",
            ),
            mc(
                "¿Qué conviene cambiar entre una versión y la siguiente?",
                ["Una sola cosa", "Todo a la vez", "Nada", "Solo el nombre del archivo"],
                "Una sola cosa",
                "Si cambias todo, no sabes qué funcionó.",
                "Cambiar una variable por versión te enseña qué produce cada efecto.",
                difficulty="Difícil",
            ),
        ],
    ),
    lesson(
        "Creatividad cada día",
        "Un hábito pequeño entrena la mirada.",
        "Difícil",
        teach(
            hook="No necesitas una hora: necesitas cinco minutos y una idea.",
            concept=(
                "Rutina: mira algo cotidiano, descríbelo con cinco palabras, genera una "
                "imagen y compara. Guarda lo que te guste. En un mes tendrás un banco de "
                "ideas y un estilo propio."
            ),
            steps=["Observa algo cotidiano.", "Descríbelo con cinco palabras.", "Genera y compara."],
            example="Una taza → «taza azul, vapor, luz de mañana, madera, calma».",
            terms=[("Banco de ideas", "Una colección de ideas que funcionaron."), ("Mirada", "La capacidad de ver detalles.")],
            mentor_line="Cinco minutos al día y tu estilo aparece solo.",
        ),
        [
            ms(
                "¿Qué hábitos entrenan tu creatividad?",
                [
                    "Observar detalles cotidianos",
                    "Guardar las ideas que funcionan",
                    "Probar una variación cada día",
                    "Copiar sin entender",
                    "Esperar a tener inspiración",
                ],
                ["Observar detalles cotidianos", "Guardar las ideas que funcionan", "Probar una variación cada día"],
                "Tres hábitos entrenan; dos te dejan quieto.",
                "Observar, guardar y variar construyen estilo. Copiar sin entender o esperar inspiración no entrena nada.",
                difficulty="Difícil",
            ),
            order(
                "Ordena tu rutina creativa de 5 minutos.",
                ["Genera y compara", "Observa algo cotidiano", "Descríbelo con cinco palabras"],
                ["Observa algo cotidiano", "Descríbelo con cinco palabras", "Genera y compara"],
                "Mira, describe y prueba.",
                "Observar → describir → generar. Ese ciclo convierte lo cotidiano en ideas.",
                difficulty="Difícil",
            ),
        ],
    ),
]
