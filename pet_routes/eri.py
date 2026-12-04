"""Ruta de Eri 🦔 · investigación, fuentes y verificación.

Etapa 1 · Básico: pedir la fuente y mirar la fecha.
Etapa 2 · Intermedio: citar bien y detectar sesgos.
Etapa 3 · Avanzado: verificar en tres pasos e investigar tu día a día.
"""

from __future__ import annotations

from pet_routes._shared import fill, lesson, mc, ms, order, teach

LESSONS = [
    lesson(
        "Pide la fuente",
        "Una respuesta sin origen es una opinión con buena letra.",
        "Fácil",
        teach(
            hook="«Lo leí en internet» no es una fuente. ¿Dónde exactamente?",
            concept=(
                "Una fuente es el lugar concreto de donde sale un dato: un documento, un "
                "estudio, una web oficial. Si la IA no puede señalarlo, trátalo como duda."
            ),
            steps=["Pide el origen del dato.", "Comprueba que exista.", "Anota de dónde salió."],
            example="«¿De qué documento sale esa cifra? Dame el enlace o el nombre».",
            terms=[("Fuente", "El origen concreto de un dato."), ("Duda", "Algo que aún no está comprobado.")],
            mentor_line="Verifica la fuente antes de creer la respuesta.",
        ),
        [
            mc(
                "¿Qué es una fuente?",
                ["El lugar concreto de donde sale un dato", "Cualquier cosa en internet", "La opinión de un amigo", "El título de la respuesta"],
                "El lugar concreto de donde sale un dato",
                "Tiene que poder señalarse con precisión.",
                "Una fuente concreta se puede abrir y comprobar; «internet» no es una fuente.",
            ),
            order(
                "Ordena cómo comprobar un dato.",
                ["Anota de dónde salió", "Pide el origen del dato", "Comprueba que exista"],
                ["Pide el origen del dato", "Comprueba que exista", "Anota de dónde salió"],
                "Pide, comprueba y registra.",
                "Pedir → comprobar → anotar. Así el dato queda verificable.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "¿Es reciente?",
        "Un dato viejo puede ser hoy falso.",
        "Fácil",
        teach(
            hook="Un precio de 2019 no te sirve para comprar hoy.",
            concept=(
                "La fecha cambia el valor de un dato. Antes de usarlo, mira cuándo se publicó "
                "y si ha habido cambios desde entonces. Lo viejo no siempre es malo, pero "
                "necesita contexto."
            ),
            steps=["Busca la fecha.", "Pregunta si sigue vigente.", "Actualiza si hace falta."],
            example="«¿Esta cifra es de este año? ¿Ha cambiado desde entonces?».",
            terms=[("Vigencia", "Si el dato sigue siendo válido."), ("Actualizar", "Buscar la versión más reciente.")],
            mentor_line="Un dato sin fecha es un dato a medias.",
        ),
        [
            mc(
                "¿Por qué importa la fecha de un dato?",
                ["Porque puede haber cambiado con el tiempo", "Porque ocupa más espacio", "Porque cambia el color", "Porque no importa"],
                "Porque puede haber cambiado con el tiempo",
                "Piensa en precios o leyes.",
                "Precios, leyes y cifras cambian. La fecha te dice si el dato sigue vigente.",
            ),
            ms(
                "¿Qué compruebas antes de usar un dato antiguo?",
                [
                    "La fecha de publicación",
                    "Si sigue vigente hoy",
                    "Si hay una versión más reciente",
                    "El color del enlace",
                    "El número de visitas",
                ],
                ["La fecha de publicación", "Si sigue vigente hoy", "Si hay una versión más reciente"],
                "Tres comprobaciones afectan al dato; dos no.",
                "Fecha, vigencia y versión reciente. El color o las visitas no dicen si el dato es cierto.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "Citar bien",
        "Citar es decir de dónde sale y poder volver a ello.",
        "Medio",
        teach(
            hook="Si alguien quiere comprobar lo que dices, ¿puede llegar a la fuente?",
            concept=(
                "Una cita útil tiene autor o institución, título, fecha y enlace. Con esos "
                "cuatro datos cualquiera puede verificarlo. Citar no es copiar: es dar crédito "
                "y permitir la comprobación."
            ),
            steps=["Anota autor o institución.", "Anota título y fecha.", "Guarda el enlace."],
            example="Ministerio X, «Informe de empleo 2026», 12 de marzo de 2026, enlace.",
            terms=[("Cita", "Referencia a la fuente."), ("Crédito", "Reconocer quién lo hizo.")],
            mentor_line="Citar bien es dejar la puerta abierta a que te comprueben.",
        ),
        [
            fill(
                "Completa los datos mínimos de una cita.",
                "Autor, [BLANK_1], fecha y [BLANK_2].",
                ["BLANK_1", "BLANK_2"],
                ["título", "enlace", "color", "contraseña"],
                {"BLANK_1": "título", "BLANK_2": "enlace"},
                "Faltan el nombre de la obra y la forma de llegar a ella.",
                "Autor, título, fecha y enlace permiten verificar la fuente.",
                difficulty="Medio",
            ),
            mc(
                "¿Qué hace útil a una cita?",
                [
                    "Que permita volver a la fuente y comprobarla",
                    "Que sea muy larga",
                    "Que use palabras difíciles",
                    "Que no tenga enlace",
                ],
                "Que permita volver a la fuente y comprobarla",
                "Piensa en la comprobación.",
                "Una cita sirve si cualquiera puede llegar a la fuente y verificar el dato.",
                difficulty="Medio",
            ),
        ],
    ),
    lesson(
        "Sesgo y confirmación",
        "Buscamos lo que confirma lo que ya creemos.",
        "Medio",
        teach(
            hook="Si solo lees lo que te da la razón, nunca aprenderás nada nuevo.",
            concept=(
                "El sesgo de confirmación es quedarte con la primera fuente que te gusta. "
                "Para evitarlo, busca una fuente que diga lo contrario y comprueba cuál tiene "
                "mejor evidencia."
            ),
            steps=["Busca la opinión contraria.", "Compara la evidencia.", "Cambia de idea si hace falta."],
            example="Antes de decidir, lee una crítica y una defensa del mismo tema.",
            terms=[("Sesgo", "Una inclinación que distorsiona."), ("Evidencia", "Pruebas que apoyan una afirmación.")],
            mentor_line="Busca la voz que te contradice. Ahí está el aprendizaje.",
        ),
        [
            mc(
                "¿Qué es el sesgo de confirmación?",
                [
                    "Quedarte solo con la información que confirma tu idea",
                    "Comprobar dos fuentes",
                    "Cambiar de opinión con datos",
                    "Leer la letra pequeña",
                ],
                "Quedarte solo con la información que confirma tu idea",
                "Piensa en «solo lo que me da la razón».",
                "El sesgo de confirmación filtra lo que no encaja con tu idea previa.",
                difficulty="Medio",
            ),
            ms(
                "¿Qué te ayuda a reducir el sesgo?",
                [
                    "Leer una fuente que te contradice",
                    "Comparar la evidencia de ambas",
                    "Aceptar cambiar de idea",
                    "Buscar solo lo que te gusta",
                    "Ignorar los datos incómodos",
                ],
                ["Leer una fuente que te contradice", "Comparar la evidencia de ambas", "Aceptar cambiar de idea"],
                "Tres actitudes abren la mente; dos la cierran.",
                "Contraste, comparación y humildad reducen el sesgo. Filtrar solo lo agradable lo aumenta.",
                difficulty="Medio",
            ),
        ],
    ),
    lesson(
        "Verificar en tres pasos",
        "Un método corto que funciona con casi todo.",
        "Difícil",
        teach(
            hook="Tres preguntas y sabrás si un dato merece confianza.",
            concept=(
                "Paso 1: ¿quién lo dice? Paso 2: ¿cuándo y con qué evidencia? Paso 3: ¿otra "
                "fuente independiente lo confirma? Si falla uno, baja la confianza."
            ),
            steps=["¿Quién lo dice?", "¿Cuándo y con qué evidencia?", "¿Otra fuente lo confirma?"],
            example="Noticia → medio → fecha y fuentes citadas → segunda agencia independiente.",
            terms=[("Independiente", "Que no copia de la misma fuente."), ("Confianza", "Cuánto te fías del dato.")],
            mentor_line="Tres preguntas y una decisión. Sin drama.",
        ),
        [
            order(
                "Ordena la verificación en tres pasos.",
                ["¿Otra fuente lo confirma?", "¿Quién lo dice?", "¿Cuándo y con qué evidencia?"],
                ["¿Quién lo dice?", "¿Cuándo y con qué evidencia?", "¿Otra fuente lo confirma?"],
                "Quién → cuándo y evidencia → confirmación externa.",
                "Autor, fecha/evidencia y confirmación independiente. Ese es el orden.",
                difficulty="Difícil",
            ),
            mc(
                "Dos webs dicen lo mismo, pero una copia de la otra. ¿Cuenta como confirmación?",
                ["No, necesitas una fuente independiente", "Sí, son dos webs", "Sí, si tienen el mismo diseño", "Solo si son del mismo autor"],
                "No, necesitas una fuente independiente",
                "Copiar no es confirmar.",
                "Si una fuente copia a la otra, solo tienes un origen. Necesitas una independiente.",
                difficulty="Difícil",
            ),
        ],
    ),
    lesson(
        "Investiga tu día a día",
        "Comprobar también sirve para decisiones pequeñas.",
        "Difícil",
        teach(
            hook="¿Merece la pena ese curso? ¿Ese remedio funciona? También se verifica.",
            concept=(
                "Antes de una decisión: busca la fuente original, mira la fecha, comprueba "
                "quién gana con ese dato y busca una opinión independiente. Cinco minutos "
                "te ahorran un error caro."
            ),
            steps=["Busca la fuente original.", "Comprueba fecha e intereses.", "Busca una opinión independiente."],
            example="Un curso con «resultados increíbles» → ¿quién lo dice y qué evidencia hay?",
            terms=[("Interés", "Quién gana si te crees el dato."), ("Original", "La fuente primera, no la copia.")],
            mentor_line="Comprobar también es cuidar tu tiempo y tu dinero.",
        ),
        [
            ms(
                "¿Qué compruebas antes de pagar por un curso o producto?",
                [
                    "La fuente original de los resultados",
                    "Quién lo recomienda y qué gana",
                    "Opiniones independientes",
                    "Solo el número de seguidores",
                    "El color de la página",
                ],
                ["La fuente original de los resultados", "Quién lo recomienda y qué gana", "Opiniones independientes"],
                "Tres comprobaciones protegen tu dinero.",
                "Origen, intereses y opiniones independientes. Seguidores o diseño no garantizan nada.",
                difficulty="Difícil",
            ),
            order(
                "Ordena una compra informada.",
                ["Busca una opinión independiente", "Busca la fuente original", "Comprueba fecha e intereses"],
                ["Busca la fuente original", "Comprueba fecha e intereses", "Busca una opinión independiente"],
                "Origen → intereses → contraste.",
                "Fuente original, luego intereses y fecha, al final una opinión independiente.",
                difficulty="Difícil",
            ),
        ],
    ),
]
