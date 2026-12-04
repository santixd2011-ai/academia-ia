"""Ruta de Kira 🦡 · datos, métricas y evaluación.

Etapa 1 · Básico: qué es medir y qué es un promedio.
Etapa 2 · Intermedio: comparar antes/después y detectar números engañosos.
Etapa 3 · Avanzado: medir tu progreso y mejorar con evidencia.
"""

from __future__ import annotations

from pet_routes._shared import exact, fill, lesson, mc, ms, order, teach

LESSONS = [
    lesson(
        "Lo que no se mide no se mejora",
        "Medir es convertir una impresión en un número comparable.",
        "Fácil",
        teach(
            hook="«Creo que voy mejor» no te dice cuánto. Un número sí.",
            concept=(
                "Medir es elegir un criterio y contarlo. Por ejemplo: respuestas correctas "
                "sobre respuestas totales. Sin criterio no hay medida; sin medida no sabes "
                "si mejoraste."
            ),
            steps=["Elige qué mides.", "Cuenta los casos.", "Compara con la última vez."],
            example="Precisión = aciertos ÷ intentos. 8 de 10 → 80 %.",
            terms=[("Métrica", "Un número que describe algo."), ("Precisión", "Aciertos sobre el total.")],
            mentor_line="Sin datos, solo hay opiniones. ¡Vamos a mirar los números!",
        ),
        [
            mc(
                "¿Qué es una métrica?",
                ["Un número que describe algo que quieres mejorar", "Una opinión sin datos", "Un tipo de gráfico", "Un color del panel"],
                "Un número que describe algo que quieres mejorar",
                "Piensa en «contar» algo concreto.",
                "Una métrica convierte una idea en un número que puedes seguir.",
            ),
            order(
                "Ordena cómo empezar a medir.",
                ["Compara con la última vez", "Elige qué mides", "Cuenta los casos"],
                ["Elige qué mides", "Cuenta los casos", "Compara con la última vez"],
                "Primero defines, luego cuentas, al final comparas.",
                "Definir → contar → comparar. Sin el primer paso, el número no significa nada.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "Promedio y base",
        "Un promedio sin base puede engañar.",
        "Fácil",
        teach(
            hook="«Sacamos un 7 de media»: ¿es bueno? Depende de la base.",
            concept=(
                "El promedio suma y divide. La base es el valor de referencia con el que "
                "comparas. Un 7 puede ser una mejora enorme o un desastre, según de dónde vengas."
            ),
            steps=["Suma los valores.", "Divide entre cuántos hay.", "Compara con la base."],
            example="Notas 6, 7 y 8 → media 7. Base anterior: 5 → mejoraste.",
            terms=[("Promedio", "Suma dividida entre el número de casos."), ("Base", "El valor de referencia para comparar.")],
            mentor_line="Un número sin contexto engaña. Siempre mira la base.",
        ),
        [
            mc(
                "Tus notas son 6, 7 y 8. ¿Cuál es el promedio?",
                ["7", "6", "8", "21"],
                "7",
                "Suma y divide entre tres.",
                "(6 + 7 + 8) ÷ 3 = 7. El promedio resume los tres valores.",
            ),
            fill(
                "Completa la idea de base.",
                "Para saber si un 7 es bueno, necesito compararlo con mi [BLANK_1] anterior.",
                ["BLANK_1"],
                ["base", "color", "contraseña", "promedio"],
                {"BLANK_1": "base"},
                "Es el valor de referencia.",
                "La base es el punto de partida con el que comparas el resultado.",
                difficulty="Fácil",
            ),
        ],
    ),
    lesson(
        "Antes y después",
        "Compara siempre contra una foto inicial.",
        "Medio",
        teach(
            hook="Si no guardas el «antes», nunca sabrás si el cambio sirvió.",
            concept=(
                "Una evaluación seria guarda una medida inicial, aplica un cambio y vuelve a "
                "medir con el mismo criterio. Si cambias el criterio a la vez, no sabes qué "
                "produjo la mejora."
            ),
            steps=["Mide el antes.", "Cambia una sola cosa.", "Mide el después igual."],
            example="Antes: 5/10 resúmenes útiles. Cambio: prompt con formato. Después: 8/10.",
            terms=[("Antes", "La medida inicial."), ("Variable", "Lo único que cambias en la prueba.")],
            mentor_line="Una prueba justa cambia una sola cosa a la vez.",
        ),
        [
            mc(
                "¿Por qué se cambia solo una cosa entre el antes y el después?",
                [
                    "Para saber qué causó la mejora",
                    "Para tardar más",
                    "Para que sea más difícil",
                    "Porque no se pueden cambiar dos",
                ],
                "Para saber qué causó la mejora",
                "Si cambias varias cosas, no sabes cuál funcionó.",
                "Cambiar una sola variable te permite atribuir el resultado a ese cambio.",
                difficulty="Medio",
            ),
            order(
                "Ordena una prueba antes/después.",
                ["Mide el después igual", "Mide el antes", "Cambia una sola cosa"],
                ["Mide el antes", "Cambia una sola cosa", "Mide el después igual"],
                "Antes → cambio → después.",
                "Medir antes, cambiar una cosa y medir igual. Ese es el orden de una prueba limpia.",
                difficulty="Medio",
            ),
        ],
    ),
    lesson(
        "Números engañosos",
        "Un dato puede ser cierto y aun así confundir.",
        "Medio",
        teach(
            hook="«El 90 % lo recomienda» con 10 personas no es lo mismo que con 10.000.",
            concept=(
                "Señales de alarma: muestra pequeña, promedio sin dispersión, gráfico con eje "
                "cortado, porcentaje sin total. Antes de creer un número, pregunta cuántos "
                "casos hay y con qué se compara."
            ),
            steps=["Pregunta cuántos casos.", "Mira la escala.", "Busca el total."],
            example="«90 % de 10» son 9 personas. «90 % de 10.000» son 9.000.",
            terms=[("Muestra", "Cuántos casos se midieron."), ("Escala", "El rango del gráfico o de la medida.")],
            mentor_line="Un porcentaje sin total es una historia a medias.",
        ),
        [
            ms(
                "¿Qué señales hacen dudar de un número?",
                [
                    "Muestra muy pequeña",
                    "Porcentaje sin total",
                    "Gráfico con el eje cortado",
                    "Explicación del método",
                    "Comparación con una base",
                ],
                ["Muestra muy pequeña", "Porcentaje sin total", "Gráfico con el eje cortado"],
                "Tres señales ocultan información; dos la muestran.",
                "Muestra pequeña, porcentaje sin total y ejes cortados exageran. Explicar el método y comparar con base es buena señal.",
                difficulty="Medio",
            ),
            mc(
                "«El 90 % lo recomienda» sin decir cuántos. ¿Qué falta?",
                ["El número total de personas", "El color del gráfico", "El nombre del autor", "La hora"],
                "El número total de personas",
                "Un porcentaje necesita un total.",
                "Sin total no sabes si son 9 personas o 9.000.",
                difficulty="Medio",
            ),
        ],
    ),
    lesson(
        "Mide tu progreso",
        "Tu precisión y tu avance también son datos.",
        "Difícil",
        teach(
            hook="¿Vas mejor que la semana pasada? Si no lo mides, solo lo intuyes.",
            concept=(
                "Precisión = aciertos ÷ intentos. Progreso = niveles completados ÷ total. "
                "Guarda el dato de cada semana y compara. Una mejora pequeña y constante "
                "vence a un día brillante."
            ),
            steps=["Cuenta aciertos e intentos.", "Calcula el porcentaje.", "Compara con la semana pasada."],
            example="30 aciertos de 40 intentos → 75 % de precisión.",
            terms=[("Precisión", "Aciertos sobre intentos."), ("Progreso", "Lo completado sobre el total.")],
            mentor_line="Pequeñas mejoras medidas suman grandes cambios.",
        ),
        [
            exact(
                "Si aciertas 30 de 40 intentos, ¿cuál es tu precisión?",
                ["75 %", "30 %", "40 %", "100 %"],
                "75 %",
                "Divide aciertos entre intentos.",
                "30 ÷ 40 = 0,75 → 75 %. Esa es tu precisión.",
                difficulty="Difícil",
            ),
            fill(
                "Completa la fórmula del progreso.",
                "Progreso = niveles [BLANK_1] ÷ niveles [BLANK_2].",
                ["BLANK_1", "BLANK_2"],
                ["completados", "totales", "borrados", "nuevos"],
                {"BLANK_1": "completados", "BLANK_2": "totales"},
                "Arriba lo que terminaste; abajo todo lo que hay.",
                "Completados ÷ totales. Así sabes qué parte del camino llevas.",
                difficulty="Difícil",
            ),
        ],
    ),
    lesson(
        "Mejora con evidencia",
        "El ciclo que convierte datos en mejoras reales.",
        "Difícil",
        teach(
            hook="Medir sin cambiar nada es solo llevar la cuenta. Medir para decidir es otra cosa.",
            concept=(
                "Ciclo: mide → encuentra el punto débil → cambia una cosa → vuelve a medir. "
                "Si el número mejora, lo mantienes; si empeora, lo reviertes. Sin drama y "
                "sin cambiar cinco cosas a la vez."
            ),
            steps=["Mide.", "Encuentra el punto débil.", "Cambia una cosa y vuelve a medir."],
            example="Precisión baja en un tipo de reto → practica ese tipo → vuelve a medir.",
            terms=[("Punto débil", "Lo que más te baja la media."), ("Revertir", "Volver al estado anterior.")],
            mentor_line="Datos → decisión → nueva medida. Ese es el ciclo.",
        ),
        [
            order(
                "Ordena el ciclo de mejora con evidencia.",
                ["Cambia una cosa y vuelve a medir", "Mide", "Encuentra el punto débil"],
                ["Mide", "Encuentra el punto débil", "Cambia una cosa y vuelve a medir"],
                "Primero el dato, luego el diagnóstico, al final el cambio.",
                "Medir → encontrar el punto débil → cambiar y medir. Así mejoras con pruebas.",
                difficulty="Difícil",
            ),
            ms(
                "¿Qué hace buena una decisión basada en datos?",
                [
                    "Comparar contra una base",
                    "Cambiar una sola cosa",
                    "Volver a medir después",
                    "Elegir el número que más gusta",
                    "Ignorar los casos malos",
                ],
                ["Comparar contra una base", "Cambiar una sola cosa", "Volver a medir después"],
                "Tres prácticas hacen la decisión fiable.",
                "Base, un solo cambio y nueva medida. Elegir el número bonito o ignorar errores es autoengaño.",
                difficulty="Difícil",
            ),
        ],
    ),
]
