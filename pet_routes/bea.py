"""Ruta de Bea 🐝 · automatización, conectar apps y agentes.

Etapa 1 · Básico: la idea de «cuando pasa X, haz Y» y conectar dos apps.
Etapa 2 · Intermedio: tu primer flujo de correo y probar antes de activar.
Etapa 3 · Avanzado: agentes que hacen tareas y automatizar tu semana.
"""

from __future__ import annotations

from pet_routes._shared import connect, exact, fill, lesson, mc, ms, order, teach

LESSONS = [
    lesson(
        "Cuando pasa X, haz Y",
        "Toda automatización tiene un disparador y una acción.",
        "Fácil",
        teach(
            hook="¿Cuántas veces copias lo mismo de una app a otra cada semana?",
            concept=(
                "Automatizar es decirle a un programa: «cuando pase X, haz Y». X es el "
                "disparador (un correo, una hora, un formulario). Y es la acción (guardar, "
                "avisar, resumir). Con esas dos piezas ya tienes un flujo."
            ),
            steps=["Elige el disparador.", "Elige la acción.", "Comprueba que ocurre sola."],
            example="Cuando llega un correo con «factura», guárdalo en una carpeta.",
            terms=[("Disparador", "El evento que inicia el flujo."), ("Acción", "Lo que hace el flujo después.")],
            mentor_line="Si lo haces tres veces igual, se puede automatizar. ¡Bzzz!",
        ),
        [
            mc(
                "En «cuando llega un correo, guárdalo en Drive», ¿qué es el disparador?",
                ["Que llegue un correo", "Guardarlo en Drive", "Drive", "El remitente"],
                "Que llegue un correo",
                "El disparador es lo que enciende el flujo.",
                "El correo que llega enciende el flujo; guardarlo es la acción.",
            ),
            order(
                "Ordena cómo se construye una automatización.",
                ["Comprueba que ocurre sola", "Elige el disparador", "Elige la acción"],
                ["Elige el disparador", "Elige la acción", "Comprueba que ocurre sola"],
                "Primero el «cuándo», luego el «entonces», al final la prueba.",
                "Disparador → acción → prueba. Sin probar no sabes si funciona.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "Conectar dos apps",
        "Las automatizaciones unen herramientas que ya usas.",
        "Fácil",
        teach(
            hook="Tu correo, tus notas y tu hoja de cálculo no se hablan entre ellos. Tú eres el mensajero.",
            concept=(
                "Herramientas como Make, Zapier o n8n conectan apps: leen algo de una y lo "
                "escriben en otra. Tú solo defines qué entra y qué sale."
            ),
            steps=["Elige la app de origen.", "Elige la app de destino.", "Mapea qué dato va a qué campo."],
            example="Gmail (origen) → Google Sheets (destino): asunto a la columna A.",
            terms=[("Conector", "La pieza que habla con una app."), ("Mapear", "Decidir qué dato va a qué campo.")],
            mentor_line="Dos apps conectadas valen más que veinte pestañas abiertas.",
        ),
        [
            connect(
                "Une cada origen con su destino natural.",
                ["Correo con factura", "Formulario de contacto"],
                ["Añadir fila a la hoja de cálculo", "Guardar el PDF en una carpeta"],
                {"L1": "R2", "L2": "R1"},
                "La factura es un archivo; el contacto es un registro.",
                "La factura se guarda como PDF; el contacto se apunta en la hoja.",
                difficulty="Fácil",
            ),
            mc(
                "¿Qué significa «mapear» un dato en un flujo?",
                [
                    "Decidir qué campo de origen va a qué campo de destino",
                    "Dibujar un mapa",
                    "Cambiar el color de la app",
                    "Borrar los datos",
                ],
                "Decidir qué campo de origen va a qué campo de destino",
                "Piensa en columnas y campos.",
                "Mapear es emparejar el dato de una app con el campo de la otra.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "Tu primer flujo de correo",
        "De un correo largo a un resumen guardado, sin tocar nada.",
        "Medio",
        teach(
            hook="Imagina que cada correo importante se resume solo y queda apuntado.",
            concept=(
                "El flujo típico es: llega el correo → se envía el texto a la IA → la IA "
                "resume → el resumen se guarda en una hoja. Cada paso usa la salida del anterior."
            ),
            steps=["Dispara con el correo.", "Envía el texto a la IA.", "Guarda el resumen en la hoja."],
            example="Gmail → OpenAI (resume en 3 líneas) → Google Sheets.",
            terms=[("Salida", "El resultado de un paso que usa el siguiente."), ("Resumen automático", "Un texto corto generado por IA.")],
            mentor_line="Un flujo bien armado trabaja mientras tú haces otra cosa.",
        ),
        [
            order(
                "Ordena el flujo de resumen de correo.",
                ["Guardar el resumen en la hoja", "Llega el correo", "La IA resume el texto"],
                ["Llega el correo", "La IA resume el texto", "Guardar el resumen en la hoja"],
                "Primero entra, luego se procesa, al final se guarda.",
                "Correo → IA → hoja. Cada paso recibe lo que produjo el anterior.",
                difficulty="Medio",
            ),
            fill(
                "Completa el flujo con las piezas correctas.",
                "Cuando llega un correo, envíalo a [BLANK_1] y guarda el [BLANK_2] en la hoja.",
                ["BLANK_1", "BLANK_2"],
                ["la IA", "resumen", "la papelera", "el remitente"],
                {"BLANK_1": "la IA", "BLANK_2": "resumen"},
                "El correo se procesa con IA y se guarda el resultado corto.",
                "El texto va a la IA y el resumen resultante se guarda en la hoja.",
                difficulty="Medio",
            ),
        ],
    ),
    lesson(
        "Probar antes de activar",
        "Un flujo sin probar es una sorpresa que no quieres.",
        "Medio",
        teach(
            hook="¿Y si el flujo se activa y manda 300 correos por error?",
            concept=(
                "Antes de activar: prueba con un dato real, revisa qué se guardó, mira los "
                "errores y pon un límite. Después actívalo y vigílalo el primer día."
            ),
            steps=["Prueba con un caso real.", "Revisa el resultado.", "Activa y vigila."],
            example="Envía un correo de prueba a ti mismo y mira si el resumen llega bien.",
            terms=[("Prueba en seco", "Ejecutar sin consecuencias reales."), ("Límite", "Máximo de ejecuciones para evitar desastres.")],
            mentor_line="Probar una vez evita explicar el desastre diez veces.",
        ),
        [
            ms(
                "¿Qué revisas antes de activar un flujo?",
                [
                    "Que el disparador sea el correcto",
                    "Que la acción guarde donde esperas",
                    "Que haya un límite de ejecuciones",
                    "Que nadie lo haya probado",
                    "Que envíe a toda la agenda",
                ],
                ["Que el disparador sea el correcto", "Que la acción guarde donde esperas", "Que haya un límite de ejecuciones"],
                "Tres comprobaciones te protegen; dos son imprudencias.",
                "Disparador correcto, destino correcto y límite. Probar es obligatorio; enviar a todos es un riesgo.",
                difficulty="Medio",
            ),
            mc(
                "¿Cuál es la forma más segura de probar un flujo de correo?",
                [
                    "Enviarlo primero a tu propio correo",
                    "Activarlo con toda la lista",
                    "Borrarlo sin probar",
                    "Quitar el disparador",
                ],
                "Enviarlo primero a tu propio correo",
                "Prueba pequeña, riesgo pequeño.",
                "Probar contigo mismo te muestra el resultado sin afectar a nadie.",
                difficulty="Medio",
            ),
        ],
    ),
    lesson(
        "Agentes que hacen tareas",
        "Un agente es un flujo que decide el siguiente paso.",
        "Difícil",
        teach(
            hook="Un flujo sigue pasos fijos. Un agente elige qué herramienta usar para lograr un objetivo.",
            concept=(
                "Un agente tiene rol, objetivo, herramientas y tareas. Tú le das el objetivo; "
                "él decide si buscar, resumir o escribir. Herramientas como CrewAI permiten "
                "definir varios agentes con roles distintos que colaboran."
            ),
            steps=["Define el rol.", "Define el objetivo.", "Dale herramientas.", "Revisa el resultado."],
            example="Agente investigador: busca 3 fuentes; agente redactor: escribe el resumen.",
            terms=[("Agente", "IA con un objetivo y herramientas para cumplirlo."), ("Herramienta", "Lo que el agente puede usar: buscar, leer, escribir.")],
            mentor_line="Un agente sin objetivo claro es solo un loro con prisa.",
        ),
        [
            mc(
                "¿Qué diferencia principal hay entre un flujo y un agente?",
                [
                    "El agente decide qué paso usar según el objetivo",
                    "El agente no necesita instrucciones",
                    "El flujo siempre es más caro",
                    "El agente solo funciona sin internet",
                ],
                "El agente decide qué paso usar según el objetivo",
                "Piensa en «seguir pasos fijos» frente a «elegir herramientas».",
                "El flujo ejecuta pasos fijos; el agente elige herramientas para alcanzar un objetivo.",
                difficulty="Difícil",
            ),
            order(
                "Ordena cómo definir un agente.",
                ["Revisa el resultado", "Define el rol y el objetivo", "Dale herramientas"],
                ["Define el rol y el objetivo", "Dale herramientas", "Revisa el resultado"],
                "Primero quién y para qué, luego con qué, al final la revisión.",
                "Rol y objetivo → herramientas → revisión. Sin revisión, el agente se desvía.",
                difficulty="Difícil",
            ),
        ],
    ),
    lesson(
        "Automatiza tu semana",
        "Elige tres tareas repetidas y quítatelas de encima.",
        "Difícil",
        teach(
            hook="No automatices todo: automatiza lo que repites y no requiere tu criterio.",
            concept=(
                "Haz una lista de tareas repetidas, marca las que son mecánicas y automatiza "
                "una por semana. Mide cuánto tiempo ahorras y revisa que el resultado siga "
                "siendo bueno."
            ),
            steps=["Apunta tareas repetidas.", "Elige una mecánica.", "Automatiza y mide el ahorro."],
            example="Cada lunes: recopilar tareas de la semana en una nota y avisar al equipo.",
            terms=[("Tarea mecánica", "Se repite igual y no necesita decidir."), ("Ahorro", "Tiempo que dejas de invertir.")],
            mentor_line="Una automatización a la semana y en un mes te sobra una tarde.",
        ),
        [
            ms(
                "¿Qué tareas conviene automatizar primero?",
                [
                    "Copiar datos de una app a otra",
                    "Enviar el mismo recordatorio cada lunes",
                    "Guardar los adjuntos de un correo",
                    "Decidir a quién contratar",
                    "Elegir el nombre de tu proyecto",
                ],
                ["Copiar datos de una app a otra", "Enviar el mismo recordatorio cada lunes", "Guardar los adjuntos de un correo"],
                "Tres son mecánicas; dos necesitan criterio humano.",
                "Lo repetitivo y mecánico se automatiza. Las decisiones con criterio se quedan contigo.",
                difficulty="Difícil",
            ),
            exact(
                "¿Qué pieza inicia un flujo cuando llega un correo?",
                ["El disparador", "La acción", "El resumen", "El conector"],
                "El disparador",
                "Es el evento que enciende el flujo.",
                "El disparador es el «cuando…». La acción es el «entonces…».",
                difficulty="Difícil",
            ),
        ],
    ),
]
