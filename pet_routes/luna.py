"""Ruta de Luna 🐰 · contexto, lectura crítica y cero inventos.

Etapa 1 · Básico: la IA solo sabe lo que le das y cómo distinguir hecho de opinión.
Etapa 2 · Intermedio: resumir sin perder lo importante y detectar invenciones.
Etapa 3 · Avanzado: pedir «no lo sé» y aplicar lectura crítica cada día.
"""

from __future__ import annotations

from pet_routes._shared import connect, fill, lesson, mc, ms, order, teach

LESSONS = [
    lesson(
        "La IA solo sabe lo que le das",
        "El contexto es la información que pones sobre la mesa antes de preguntar.",
        "Fácil",
        teach(
            hook="¿Por qué la IA a veces responde cosas que no tienen nada que ver?",
            concept=(
                "La IA no conoce tu vida ni tu documento. Solo trabaja con lo que tú le "
                "das en el mensaje. Eso se llama contexto, y sin él rellena huecos."
            ),
            steps=["Pega el texto o explica la situación.", "Di qué quieres saber.", "Revisa si usó tu información."],
            example="«Con este texto sobre mi clase, hazme 3 preguntas de repaso».",
            terms=[("Contexto", "La información que acompaña tu pregunta."), ("Rellenar huecos", "Inventar lo que falta cuando no hay contexto.")],
            mentor_line="Menos ruido, más contexto útil. Así piensa la IA.",
        ),
        [
            mc(
                "¿Qué necesita la IA para responder sobre tu documento?",
                ["Que le des el texto o los datos", "Que adivine el contenido", "Que le pagues más", "Que reinicies el ordenador"],
                "Que le des el texto o los datos",
                "La IA no ve tus archivos si no se los das.",
                "Sin contexto, la IA solo puede improvisar. Dale el texto y mejora la respuesta.",
            ),
            order(
                "Ordena cómo dar buen contexto.",
                ["Revisa si usó tu información", "Pega el texto o explica la situación", "Di qué quieres saber"],
                ["Pega el texto o explica la situación", "Di qué quieres saber", "Revisa si usó tu información"],
                "Primero los datos, luego la pregunta, al final la comprobación.",
                "Contexto → pregunta → revisión. Ese orden evita respuestas inventadas.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "Hecho, opinión o invento",
        "Separa lo que el texto afirma de lo que tú crees.",
        "Fácil",
        teach(
            hook="«El cielo es azul» y «el cielo es bonito» no son lo mismo.",
            concept=(
                "Un hecho se puede comprobar. Una opinión depende de quien habla. Un invento "
                "parece un hecho pero no tiene fuente. La IA mezcla los tres si no la guías."
            ),
            steps=["Busca la frase en el texto.", "Pregúntate si se puede comprobar.", "Marca si falta la fuente."],
            example="Hecho: «la reunión es el martes». Opinión: «la reunión será aburrida».",
            terms=[("Hecho", "Algo comprobable."), ("Opinión", "Una valoración personal."), ("Invento", "Un dato sin fuente.")],
            mentor_line="Separa hecho de opinión y no te colarán un invento.",
        ),
        [
            mc(
                "¿Cuál de estas frases es un hecho comprobable?",
                ["La reunión es el martes a las 9:00", "La reunión será aburrida", "Ese profesor explica fatal", "Este plan es el mejor"],
                "La reunión es el martes a las 9:00",
                "Un hecho se puede mirar en el calendario.",
                "Día y hora se comprueban; «aburrida» o «mejor» son opiniones.",
            ),
            fill(
                "Completa la frase con la pieza que falta.",
                "El texto dice que [BLANK_1]; eso es un [BLANK_2] porque se puede comprobar.",
                ["BLANK_1", "BLANK_2"],
                ["la reunión es el martes", "hecho", "opinión", "invento"],
                {"BLANK_1": "la reunión es el martes", "BLANK_2": "hecho"},
                "Elige el dato del texto y la categoría comprobable.",
                "Un dato con fecha y hora es un hecho; se puede verificar.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "Resumir sin perder lo importante",
        "Un buen resumen conserva la idea principal y quita el ruido.",
        "Medio",
        teach(
            hook="Un resumen malo corta por donde no debe y te deja sin lo esencial.",
            concept=(
                "Para resumir bien: identifica la idea principal, conserva los datos clave "
                "(quién, qué, cuándo) y elimina ejemplos repetidos. Pide el resumen en un "
                "formato concreto: 3 bullets, una frase, una tabla."
            ),
            steps=["Lee y marca la idea principal.", "Conserva datos clave.", "Pide el formato del resumen."],
            example="«Resume en 3 bullets: idea principal, dato clave y conclusión».",
            terms=[("Idea principal", "De qué va el texto en una frase."), ("Ruido", "Detalles que no cambian el significado.")],
            mentor_line="Resumir es elegir. Si lo metes todo, no has resumido nada.",
        ),
        [
            order(
                "Ordena los pasos para resumir bien.",
                ["Pide el formato del resumen", "Marca la idea principal", "Conserva los datos clave"],
                ["Marca la idea principal", "Conserva los datos clave", "Pide el formato del resumen"],
                "Primero entiendes, luego conservas, al final das forma.",
                "Idea → datos clave → formato. Así el resumen sirve de verdad.",
                difficulty="Medio",
            ),
            mc(
                "¿Cuál es el mejor encargo para resumir un informe?",
                [
                    "Resume en 3 bullets: idea principal, cifra clave y conclusión.",
                    "Resume esto.",
                    "Dime algo del informe.",
                    "Copia el informe entero.",
                ],
                "Resume en 3 bullets: idea principal, cifra clave y conclusión.",
                "Fíjate en el formato y en lo que debe conservar.",
                "Un encargo con formato y prioridades produce un resumen útil, no un corta-pega.",
                difficulty="Medio",
            ),
        ],
    ),
    lesson(
        "Cuando la IA inventa",
        "Las alucinaciones suenan seguras, pero no tienen fuente.",
        "Medio",
        teach(
            hook="La IA puede decir un dato falso con total confianza. ¿Cómo lo detectas?",
            concept=(
                "Una alucinación es información inventada que parece real: fechas, citas, "
                "estudios o nombres que no existen. La señal de alarma es la falta de fuente "
                "y la precisión sospechosa. Pide siempre de dónde sale."
            ),
            steps=["Pide la fuente del dato.", "Compruébala en otro sitio.", "Si no existe, descarta el dato."],
            example="«¿De qué documento sale esa cifra? Si no lo sabes, di “no lo sé”».",
            terms=[("Alucinación", "Dato inventado que suena real."), ("Fuente", "El lugar de donde sale la información.")],
            mentor_line="Si no hay fuente, no es un dato: es una sospecha.",
        ),
        [
            mc(
                "La IA te da una cifra sin fuente. ¿Qué haces?",
                ["Pedir la fuente y comprobarla", "Copiarla tal cual", "Publicarla rápido", "Asumir que es cierta"],
                "Pedir la fuente y comprobarla",
                "Sin origen no hay dato fiable.",
                "Toda cifra necesita origen. Si no lo tiene, no la uses.",
                difficulty="Medio",
            ),
            ms(
                "¿Qué señales apuntan a una invención?",
                [
                    "Cita un estudio que no existe",
                    "No puede dar la fuente",
                    "La fecha no coincide con nada",
                    "Explica el paso a paso",
                    "Reconoce que no lo sabe",
                ],
                ["Cita un estudio que no existe", "No puede dar la fuente", "La fecha no coincide con nada"],
                "Tres señales son de alarma; dos son buenas prácticas.",
                "Fuente inexistente, falta de origen y fechas raras son señales de alucinación. Explicar o admitir duda es sano.",
                difficulty="Medio",
            ),
        ],
    ),
    lesson(
        "Pedir «no lo sé»",
        "Enseñar a la IA a admitir lo que no sabe.",
        "Difícil",
        teach(
            hook="Una IA que nunca duda es peligrosa. Una que dice «no lo sé» es útil.",
            concept=(
                "Puedes pedir explícitamente: «usa solo el texto que te doy; si falta algo, "
                "responde NO LO SÉ». Eso reduce inventos y te muestra qué información falta."
            ),
            steps=["Delimita la fuente.", "Prohíbe inventar.", "Pide que señale lo que falta."],
            example="«Responde solo con el texto. Si la respuesta no está, escribe NO LO SÉ y di qué falta».",
            terms=[("Delimitar", "Decir exactamente qué información puede usar."), ("Abstenerse", "No responder cuando falta información.")],
            mentor_line="«No lo sé» también es una respuesta de calidad.",
        ),
        [
            fill(
                "Completa la instrucción para evitar inventos.",
                "Usa solo el [BLANK_1] que te doy. Si falta algo, responde [BLANK_2].",
                ["BLANK_1", "BLANK_2"],
                ["texto", "NO LO SÉ", "internet", "lo que recuerdes"],
                {"BLANK_1": "texto", "BLANK_2": "NO LO SÉ"},
                "Delimita la fuente y ordena abstenerse.",
                "«Solo el texto» + «NO LO SÉ» evita que la IA rellene huecos con invenciones.",
                difficulty="Difícil",
            ),
            mc(
                "¿Qué consigues al pedir «si falta información, di NO LO SÉ»?",
                [
                    "Menos respuestas inventadas y más claridad sobre lo que falta",
                    "Respuestas más largas",
                    "Que la IA sea más rápida",
                    "Que no necesite contexto",
                ],
                "Menos respuestas inventadas y más claridad sobre lo que falta",
                "Piensa en el efecto sobre la fiabilidad.",
                "La abstención explícita convierte un hueco invisible en una pregunta útil.",
                difficulty="Difícil",
            ),
        ],
    ),
    lesson(
        "Lectura crítica cada día",
        "Convierte la comprobación en un hábito de 2 minutos.",
        "Difícil",
        teach(
            hook="Leer crítico no es desconfiar de todo: es comprobar lo justo.",
            concept=(
                "Rutina corta: separa hecho de opinión, busca la fuente, mira la fecha y "
                "compara con otra fuente. Si algo no cuadra, no lo repitas."
            ),
            steps=["Separa hecho y opinión.", "Busca la fuente y la fecha.", "Contrasta con otra fuente."],
            example="Antes de reenviar una noticia: ¿quién lo dice, cuándo y quién más lo confirma?",
            terms=[("Contrastar", "Comparar con otra fuente independiente."), ("Fecha", "Cuándo se publicó el dato.")],
            mentor_line="Dos minutos de comprobación te ahorran un mes de bulos.",
        ),
        [
            connect(
                "Une cada comprobación con su pregunta.",
                ["Fuente", "Fecha", "Contraste"],
                ["¿Cuándo se publicó?", "¿Quién más lo confirma?", "¿Quién lo dice?"],
                {"L1": "R3", "L2": "R1", "L3": "R2"},
                "Cada palabra tiene una pregunta gemela.",
                "Fuente → quién lo dice. Fecha → cuándo. Contraste → quién más lo confirma.",
                difficulty="Difícil",
            ),
            ms(
                "¿Qué hábitos de lectura crítica te protegen?",
                [
                    "Comprobar la fuente",
                    "Mirar la fecha",
                    "Contrastar con otra fuente",
                    "Reenviar sin leer",
                    "Confiar solo en el titular",
                ],
                ["Comprobar la fuente", "Mirar la fecha", "Contrastar con otra fuente"],
                "Tres hábitos buenos; dos atajos peligrosos.",
                "Fuente, fecha y contraste son la base. Reenviar sin leer o quedarse en el titular propaga errores.",
                difficulty="Difícil",
            ),
        ],
    ),
]
